"""Finite Fourier certificates and sparse unit-distance graphs.

See Sparse unit-distance graphs and the probabilistic Hadwiger--Nelson
problem, Theorems 1 and 2 and Corollary 3. The normal output is a finite
specification. A listed realization is checked independently on its exact
coordinates and on every colour assignment. No floating-point operations.
"""
import argparse
from fractions import Fraction as F
from itertools import count, product
import json
from math import comb
from pathlib import Path

from hn_radicals import exact_subset, read, replay, small_example, specification
from hn_witness import integer, require


def log_ceiling(k, u):
    """ceil(u log_2 k) using integer mantissas, even for large u.

    A triple (a,b,s) encloses a value between a*2^s and b*2^s.
    Refine until both endpoints lie in a single dyadic interval.
    """
    require(integer(k) >= 2 and integer(u) > 0, "log domain")
    if not k & (k-1):
        return u * (k.bit_length()-1)
    bits = max(16, k.bit_length(), u.bit_length()+4)
    while True:
        def multiply(x, y):
            a, b, s = x
            c, d, t = y
            lo, hi = a*c, b*d
            shift = max(0, hi.bit_length()-bits)
            return lo >> shift, -((-hi) >> shift), s+t+shift

        power, acc, exponent = (k, k, 0), (1, 1, 0), u
        while exponent:
            if exponent & 1:
                acc = multiply(acc, power)
            power = multiply(power, power)
            exponent //= 2
        a, b, s = acc
        if a.bit_length() == b.bit_length():
            # k has an odd prime factor. k**u cannot be a power of two.
            return a.bit_length()+s
        bits *= 2  # Eventually no rounding is needed.


def convolution(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def coordinate_polynomial(p, J, j):
    """Even coefficients of B_j, multiplied by (2a-1)!!."""
    require(integer(p) >= 1 and integer(J) >= 1 and abs(integer(j)) <= p, "coordinate")
    coeff = [0]*(1+J//2)
    # row is (1+x)^l (1-x)^(J-l). Update by (1+x)/(1-x).
    row = [(-1)**i * comb(J, i) for i in range(J+1)]
    for l in range(J+1):
        scale = comb(J, l)*max(0, J-abs(p*(2*l-J)-j*J))
        if scale:
            for a in range(len(coeff)):
                coeff[a] += scale*row[2*a]
        if l < J:
            nxt = [1]
            for i in range(1, J+1):
                nxt.append(nxt[-1]+row[i]+row[i-1])
            row = nxt
    factor = 1
    for a in range(len(coeff)):
        coeff[a] *= factor
        factor *= 2*a+1
    return coeff


def rounded_mass(p, J, displacement):
    """Exact unreduced numerator and denominator for any small p,J."""
    n = len(displacement)
    require(n >= 2, "dimension")
    row = [1]
    for j in displacement:
        row = convolution(row, coordinate_polynomial(p, J, j))
    multiplier = 1
    numerator = 0
    for a in range(n*J//2, -1, -1):
        if a < len(row):
            numerator += row[a]*multiplier
        if a:
            multiplier *= n+2*(a-1)
    denominator = multiplier*(J << J)**n
    require(0 <= numerator <= denominator, "moment expansion")
    return numerator, denominator


def on_shell(p, displacement):
    """Test abs(norm(d)-p) <= sqrt(n) by integers."""
    require(integer(p) >= 1 and len(displacement) >= 2, "grid")
    if any(abs(integer(j)) > p for j in displacement):
        return False
    a = sum(j*j for j in displacement)
    return a > 0 and max(0, a+p*p-len(displacement))**2 <= 4*a*p*p


def decode(code, n):
    """Read a finite sequence of natural numbers after the leading one bit.

    Each field x >= 0 is the binary expansion of x+1, prefixed by one
    zero per nonleading bit. Signed entries have order 0,-1,1,-2,2,...
    """
    require(integer(code) > 0 and integer(n) >= 2, "positive code, dimension >= 2")
    bits, pos = bin(code)[3:], 0

    def unit():
        nonlocal pos
        start = bits.find("1", pos)
        end = 2*start-pos+1
        require(start >= pos and end <= len(bits), "truncated field")
        pos = end
        return int(bits[start:end], 2)-1

    def signed():
        j = unit()
        return -(j//2+1) if j % 2 else j//2

    def length():
        size = unit()
        require(size <= len(bits)-pos, "truncated list")
        return size

    triples = [[unit(), signed(), signed()] for _ in range(length())]
    denominator = unit()
    points = []
    for _ in range(length()):
        terms = [[unit(), signed(), signed()] for _ in range(length())]
        points.append({"terms": terms, "levels": [unit() for _ in range(n-2)]})
    edges = [[unit(), unit()] for _ in range(length())]
    require(pos == len(bits), "trailing fields")
    return {"coordinates": {"triples": triples, "denominator": denominator,
                            "points": points}, "edges": edges}


def encode(witness):
    """Inverse of decode for a well-formed witness, using its own dimension."""
    fields = []

    def unit(x):
        require(integer(x) >= 0, "negative field")
        bits = bin(x+1)[2:]
        fields.append("0"*(len(bits)-1) + bits)

    def signed(x):
        unit(2*abs(integer(x))-(x < 0))

    def table(rows):
        unit(len(rows))
        for i, a, b in rows:
            unit(i)
            signed(a)
            signed(b)

    coords = witness["coordinates"]
    table(coords["triples"])
    unit(coords["denominator"])
    unit(len(coords["points"]))
    for point in coords["points"]:
        table(point["terms"])
        for level in point["levels"]:
            unit(level)
    unit(len(witness["edges"]))
    for i, j in witness["edges"]:
        unit(i)
        unit(j)
    return int("1"+"".join(fields), 2)


def candidates(n, k, p):
    """Short examples to try before the universal enumeration."""
    if k == 2:
        points = [{"terms": terms, "levels": [0]*(n-2)} for terms in
                  ([], [[0, 2, 0]], [[0, 1, 0], [1, 0, 1]])]
        yield {"triples": [[3, 0, 0]], "denominator": 2, "points": points}
    if k in (3, 4) and k-1 <= n:
        result = small_example(k-1, k, p)
        for point in result["points"]:
            point["levels"].extend([0]*(n-k+1))
        yield result


def edge_statistics(vertices, edges, k, max_assignments=None):
    """Return exact minimum agreement and the first minimizing colouring."""
    require(integer(k) >= 2 and integer(vertices) >= 2, "vertices and colours")
    require(type(edges) is list and edges, "nonempty edge list")
    degrees, previous = [0]*vertices, (-1, -1)
    for edge in edges:
        require(type(edge) is list and len(edge) == 2, "edge format")
        i, j = map(integer, edge)
        require(0 <= i < j < vertices and previous < (i, j), "edge order or range")
        previous = i, j
        degrees[i] += 1
        degrees[j] += 1
    if max_assignments is not None:
        require(integer(max_assignments) >= 1 and vertices < max_assignments.bit_length()
                and k**vertices <= max_assignments, "colouring work limit")
    best, colors = len(edges)+1, None
    for c in product(range(k), repeat=vertices):
        cost = 0
        for i, j in edges:
            cost += c[i] == c[j]
            if cost >= best:
                break
        if cost < best:
            best, colors = cost, list(c)
            if best == 0:
                break
    return {"max_degree": max(degrees), "minimum_agreeing_edges": best,
            "minimum_fraction": str(F(best, len(edges))), "minimizer": colors}


def realization(spec, witness, max_assignments=None):
    """Check a finite graph against a freshly verified specification."""
    require(type(witness) is dict and set(witness) == {"coordinates", "edges"}, "witness")
    coords, edges = witness["coordinates"], witness["edges"]
    require(type(coords) is dict and type(coords.get("points")) is list
            and type(coords.get("triples")) is list, "coordinate arrays")
    vertices, k = len(coords["points"]), spec["excluded_colors"]
    bound = spec["bound"]
    stats = edge_statistics(vertices, edges, k, max_assignments)
    require(stats["max_degree"] <= bound["maximum_degree"], "degree bound")
    require(F(stats["minimum_fraction"]) >= F(bound["minimum_fraction"]), "fraction too low")
    graph = exact_subset(spec, coords, max_nodes=0, max_vertices=vertices,
                         max_roots=2*len(coords["triples"]))
    units = set(map(tuple, graph["edges"]))
    require(all(tuple(e) in units for e in edges), "nonunit edge")
    return {**witness, "vertices": vertices, "unit_pairs": len(units),
            "selected_edges": len(edges), **stats}


def first_witness(spec, start=1, stop=None):
    """First passing code in [start, stop), or None after an empty search.

    This is the exhaustive fallback. It terminates in the unbounded
    integer model for the complete search from 1 on a verified input.
    The default CLI does not launch this impracticable enumeration.
    """
    n = spec["dimension"]
    require(integer(start) >= 1 and (stop is None or integer(stop) >= start), "code range")
    for code in (count(start) if stop is None else range(start, stop)):
        try:
            witness = decode(code, n)
            if len(witness["coordinates"]["points"]) <= spec["excluded_colors"]:
                continue
            result = realization(spec, witness)
        except ValueError:
            continue
        return result
    return None


def sparse_specification(data, max_assignments=2_000_000, max_work=5_000_000):
    """Verify the labelled certificate first. Do not trust a saved graph."""
    record = specification(data, max_assignments, max_work)
    spec = record["graph"]
    n, k = spec["dimension"], spec["excluded_colors"]
    rho, u = F(spec["normalised_gap"]), spec["bound"]["u"]
    require(0 < rho <= F(1, k) and k <= u, "incompatible gap and palette")
    j = log_ceiling(k, u)
    spec["bound"].update(maximum_degree=24*j, minimum_fraction=str(rho/2))
    spec["parameters"] = {
        "epsilon": str(F(1, 4096*u)), "binomial_trials": (4096*n*spec["grid"]["p"]*u)**2,
        "rotation_accuracy_parameter": 32*u, "J0": j, "q": 6*j,
    }
    spec["generator"] = [
        "Use one common list of radicals and one denominator as in Theorem 1, "
        "with the coordinate format of hn_radicals.exact_subset.",
        "Try the small configurations from hn_sparse.candidates with every unit "
        "pair. Accept a graph only after checking the degree and minimum fraction.",
        "Otherwise use hn_sparse.first_witness from code 1. Read triples, denominator, "
        "points and a sorted list of distinct unordered edges. Omitted unit pairs "
        "are allowed. Reject invalid descriptions, coincidences and nonunit edges.",
        "Check the degree and minimum monochromatic fraction by integer arithmetic "
        "over every colouring. Return the first passing graph.",
    ]
    spec["representation"] = "symbolic"
    for coords in candidates(n, k, spec["grid"]["p"]):
        vertices = len(coords["points"])
        full = exact_subset(spec, coords, max_nodes=0, max_vertices=vertices)
        stats = edge_statistics(vertices, full["edges"], k)
        if (F(stats["minimum_fraction"]) >= rho/2
                and stats["max_degree"] <= 24*j):
            witness = {"coordinates": coords, "edges": full["edges"]}
            code = encode(witness)
            spec["realization"] = realization(spec, decode(code, n))
            spec["realization"]["binary_code"] = bin(code)[2:]
            spec["representation"] = "explicit"
            break
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--replay", type=Path, help="recompute and compare every field")
    parser.add_argument("--witness", type=Path, help="also check a supplied finite graph")
    parser.add_argument("--max-assignments", type=int, default=2_000_000)
    parser.add_argument("--max-work", type=int, default=5_000_000)
    args = parser.parse_args()
    try:
        record = sparse_specification(read(args.input), args.max_assignments, args.max_work)
        if args.witness:
            record["additional_witness"] = realization(
                record["graph"], read(args.witness), args.max_assignments)
        if args.replay:
            replay(record, read(args.replay))
            print("Verified", args.replay.name, record["graph"]["representation"],
                  "maximum degree bound", record["graph"]["bound"]["maximum_degree"])
        else:
            print(json.dumps(record, indent=2, ensure_ascii=False))
    except (ValueError, KeyError, TypeError, OSError, ArithmeticError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
