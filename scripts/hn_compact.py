"""Exact finite tests for Compact colour spaces and distance constraints on Euclidean trees.

Run this file with Python 3.11 or later, no arguments and no dependencies.
All inequalities use integers or fractions. The finite models test identities,
implications and constants. They do not establish the analytic estimates, the
rotation theorem or the compactness arguments used in the article.
"""

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, prod
import sys


class Failure(RuntimeError):
    """An exact check failed."""


def require(condition, message):
    if not condition:
        raise Failure(message)


def rejects(reason, function, *args):
    """An invalid variant must fail the intended test."""
    try:
        function(*args)
    except Failure as error:
        if str(error) == reason:
            return 1
        raise
    raise Failure(f"invalid variant accepted ({reason})")


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def check_factor(matrix, factors, row_first):
    """Lemma 3 and Theorem 4. The sqrt(Delta) cancels in these identities."""
    q = len(matrix)
    delta = min(max(map(sum, matrix)), max(map(sum, zip(*matrix))))
    if delta == 0:
        require(not any(map(any, matrix)), "zero matrix")
    # factors contain the unscaled vectors v and b. Scale only the row
    # or the column vector, as selected by the smaller degree bound.
    for v, b in factors:
        dense, unit = (v, b) if row_first else (b, v)
        require(dot(dense, dense) <= delta, "degree factor")
        require(dot(unit, unit) == 1, "unit factor")
    for i, j in product(range(q), repeat=2):
        v, b = factors[i]
        w, d = factors[j]
        require(dot(v, d) == matrix[i][j], "ordered pair")
        plus = dot(tuple(x+y for x, y in zip(v, b)),
                   tuple(x+y for x, y in zip(w, d)))
        minus = dot(tuple(x-y for x, y in zip(v, b)),
                    tuple(x-y for x, y in zip(w, d)))
        require(plus-minus == 2*(matrix[i][j]+matrix[j][i]), "two orders")
    return q*q


def matrices():
    total = endpoints = 0
    for q in (1, 2, 3):
        units = [tuple(int(i == j) for j in range(q)) for i in range(q)]
        for flat in product((0, 1), repeat=q*q):
            rows = tuple(flat[q*i:q*i+q] for i in range(q))
            columns = tuple(zip(*rows))
            row_first = max(map(sum, rows)) <= max(map(sum, columns))
            factors = tuple(zip(rows, units) if row_first else zip(units, columns))
            total += 1
            endpoints += check_factor(rows, factors, row_first)
    require((total, endpoints) == (530, 4674), "matrix totals")
    return f"matrices={total} ordered_endpoints={endpoints}"


# Lemma 5. Both the illustrative four quarter-turns and the actual rational
# rotation rule of the paper are tested. One length has missing edge mass.
POINTS = ((0, 0), (1, 0), (1, 1))
WEIGHTS = (((0, 1, F(1, 4)), (1, 2, F(1, 4))), ((0, 2, F(1)),))
QUARTERS = ((1, 0), (0, 1), (-1, 0), (0, -1))
RATIONAL = tuple((F(1-a*a, 1+a*a), F(2*a, 1+a*a)) for a in range(1, 5))


def add(u, v):
    return u[0]+v[0], u[1]+v[1]


def rotate(point, rotation):
    x, y = point
    c, s = rotation
    return c*x-s*y, s*x+c*y


def step_law(weights):
    r = len(weights)
    steps = []
    for j, edges in enumerate(weights):
        mass = sum(w for i, k, w in edges)
        require(mass <= 1, "edge mass")
        for i, k, w in edges:
            require(i != k and type(w) is F and w > 0, "genuine step")
            steps.extend(((j, i, k, w/(2*r)), (j, k, i, w/(2*r))))
        if mass < 1:
            steps.append((j, 0, 0, (1-mass)/r))
    require(sum(w for _, _, _, w in steps) == 1, "step law")
    return steps


def diffusion(rotations, weights=WEIGHTS, squares=(1, 2)):
    r, slots, k = len(weights), 2, len(rotations)
    steps = step_law(weights)
    require(all(dot(rot, rot) == 1 for rot in rotations), "unit rotation")
    require(len(set(rotations)) == k, "distinct rotations")
    images = [tuple(rotate(z, rot) for z in POINTS) for rot in rotations]
    common, direct = defaultdict(F), defaultdict(F)
    collisions = F()
    trials = 0
    for turns in product(images, repeat=slots):
        for draws in product(steps, repeat=slots):
            trials += 1
            mass = prod(d[3] for d in draws)/k**slots
            starts = [turn[d[1]] for turn, d in zip(turns, draws)]
            x = add(*starts)
            destinations = []
            for i, (j, a, b, _) in enumerate(draws):
                base = starts[1-i]
                turn = turns[i]
                if a != b:
                    y = add(base, turn[b])
                    require(sum((v-w)**2 for v, w in zip(x, y)) == squares[j],
                            "exact distance")
                    destinations.append(y)
                    common[j, x, y] += mass*F(r, slots)
                # Resample the distinguished edge by the unnormalized law
                # for each label, keeping only the other point in the sum.
                for label, edges in enumerate(weights):
                    for p, q, w in edges:
                        v = add(base, turn[p])
                        z = add(base, turn[q])
                        direct[label, v, z] += mass*w/(2*slots)
                        direct[label, z, v] += mass*w/(2*slots)
            if len(destinations) == 2 and destinations[0] == destinations[1]:
                collisions += mass
    require(common == direct, "conditioning identity")
    for label, edges in enumerate(weights):
        require(sum(w for (j, _, _), w in common.items() if j == label)
                == sum(w for _, _, w in edges), "label mass")
    require(0 < collisions <= F(1, k), "collision bound")
    return trials, len(common), collisions


def check_diffusion():
    quarter = diffusion(QUARTERS)
    rational = diffusion(RATIONAL)
    require(quarter == (784, 128, F(5, 64)), "quarter-turn totals")
    require(rational == (784, 216, F(9, 256)), "rational rotation totals")
    # Repeat one length with its own index. Now r/J = 3/2, so the test
    # would detect omission of this multiplier in the common-point law.
    repeated = diffusion(QUARTERS, WEIGHTS+(WEIGHTS[0],), (1, 2, 1))
    require(repeated == (2304, 200, F(1, 18)), "repeated length totals")
    return (f"diffusion two_label_trials_per_law={quarter[0]} quarter_entries={quarter[1]} "
            f"quarter_collisions={quarter[2]} rational_entries={rational[1]} "
            f"rational_collisions={rational[2]}\n"
            f"repeated_length trials={repeated[0]} entries={repeated[1]} "
            f"collisions={repeated[2]}")


def adjacency(n, edges):
    rows = [0]*n
    for x, y in edges:
        rows[x] |= 1 << y
        rows[y] |= 1 << x
    return tuple(rows)


def bit_test(rows, parent, allowed, threshold):
    """Lemma 6. Encode each set of host vertices by a bit mask."""
    marked = list(allowed)
    for i in reversed(range(1, len(allowed))):
        counts = [(a & marked[i]).bit_count() for a in rows]
        bit = sum(1 << z for z, count in enumerate(counts) if count >= threshold)
        marked[parent[i-1]] &= bit
        for z, count in enumerate(counts):
            if not (bit >> z) & 1:
                require(count < len(allowed), "exceptional degree")
    return bool(marked[0])


def injective(rows, parent):
    return [v for v in permutations(range(len(rows)), len(parent)+1)
            if all((rows[v[p]] >> v[i]) & 1 for i, p in enumerate(parent, 1))]


def binary_hosts(n):
    full = (1 << n)-1
    for bits in range(full+1):
        yield (full ^ bits, bits), tuple((bits >> z) & 1 for z in range(n))


def check_witness(success, occurs):
    require(not success or occurs, "missing injective witness")


def trees():
    cases = absent = success = folded = 0
    pairs = tuple(combinations(range(4), 2))
    hosts = [adjacency(4, [e for e, keep in zip(pairs, flags) if keep])
             for flags in product((False, True), repeat=len(pairs))]
    hosts.append(adjacency(6, combinations(range(6), 2)))
    for rows in hosts:
        for m in range(2, 5):
            for parent in product(*(range(i) for i in range(1, m))):
                embeddings = injective(rows, parent)
                for masks, colours in binary_hosts(len(rows)):
                    seen = {tuple(colours[z] for z in v) for v in embeddings}
                    for goal in product((0, 1), repeat=m):
                        allowed = [masks[c] for c in goal]
                        passes = bit_test(rows, parent, allowed, m)
                        occurs = goal in seen
                        check_witness(passes, occurs)
                        cases += 1
                        success += passes
                        absent += not occurs
                        if (parent == (0, 0) and goal[1] == goal[2] and not occurs
                                and any(colours[z] == goal[0] and rows[z] & allowed[1]
                                        for z in range(len(rows)))):
                            folded += 1
    require((cases, absent, success, folded) == (126208, 105736, 1702, 1660),
            "tree totals")
    return (f"trees={cases} absent={absent} root_success={success} "
            f"folded_only_stars={folded}")


# Exact scalar samples from Lemma 5, Theorem 9 and Theorem 15. The exponent
# is 1/kappa, so both cases of the radial estimate can be checked integrally.
def scalar(n, h, m, u, scale, slots, rotations):
    r = m
    require(slots >= 1 and rotations >= 1, "positive schedule")
    require(F(r, slots)*(m+F(comb(slots, 2), rotations)) <= F(1, 4*u),
            "collision budget")
    power = 2 if n == 2 else 1
    radius = h-1
    distance = radius*scale**power
    require(F(radius, distance) == F(1, scale)**power, "length exponent")
    delta = F(16*n, scale)
    proper = F(m*comb(h, 2), 8*u)
    shift = 2*h*(m-1)*delta
    exceptional = F(h*h*(m-1), 2*u)
    require(proper <= F(1, 16), "properness budget")
    require(shift <= F(1, 2), "long-edge shift")
    require(exceptional < F(1, 4), "exceptional budget")
    require(proper+shift+exceptional < F(13, 16), "tree contradiction")
    # For the separate perturbation theorem m counts edge occurrences.
    old, new = (32*n*m)**power, (32*n*m)**power+1
    require(F(abs(new-old), min(old, new)) == F(1, 32*n*m)**power,
            "perturbation exponent")
    lower = 1-m*F(16*n, 32*n*m)
    upper = F(m, 2*(2*m))
    require((lower, upper) == (F(1, 2), F(1, 4)), "perturbation gap")


def scalars():
    count = 0
    for n, h, m in product((2, 3, 4, 1024), (2, 3, 11, 65536), (2, 3, 103, 10**7)):
        u = 2*m*h*h
        scale = 64*n*(m-1)*h
        slots = 8*m*u*m
        rotations = 4*m*u*slots
        scalar(n, h, m, u, scale, slots, rotations)
        count += 1
    require(count == 64, "scalar totals")
    return f"scalar_schedules={count}"


def cyclic():
    """Theorem 15, (35)-(39), on a four-cycle with a two-vertex test graph.

    S = (63*mean + I)/64 has shift defect at most 2/64 on normalized L2.
    Enumerate both orientations of the test edge and every binary bit table.
    """
    n, h = 4, 2
    idx = range(n)
    tables = tuple(product((0, 1), repeat=n))
    eta = F(1, 64)
    delta = 2*eta

    def mean(xs):
        return F(sum(xs), n)

    def smooth(xs):
        central = (1-eta)*mean(xs)
        return tuple(central+eta*x for x in xs)

    def miss(p, bits):
        return mean(v for v, bit in zip(p, bits) if not bit)

    edge_cases = path_cases = shifts = positive = 0
    for f in tables:
        q = tuple(F((f[x] == f[(x+1) % n])+(f[x] == f[(x-1) % n]), 2)
                  for x in idx)
        failure = mean(q)
        p = [[F(0)]*n for _ in range(2)]
        for x, step in product(idx, (-1, 1)):
            y = (x+step) % n
            if f[x] != f[y]:
                p[f[x]][x] += F(1, 2)
                p[f[y]][y] += F(1, 2)
        for colour in (0, 1):
            v = p[colour]
            require(mean(v) == 1-failure, "representative mass")
            require(all(v[x] <= h*int(f[x] == colour) for x in idx), "density cap")
            require(mean(y*y for y in v) <= h, "mean square")
            for bits in tables:
                error = mean((v[x]-1+q[x])*bits[x] for x in idx)
                variation = max(mean((bits[(x+t) % n]-bits[x])**2 for x in idx)
                                for t in (-1, 1))
                require(error**2 <= h*variation, "representative shift")
                shifts += 1
            excess = mean(max(0, y-1) for y in smooth(v))
            require(excess**2 <= h*delta**2, "positive excess")
            positive += excess > 0
        losses = {(c, b): miss(p[c], b) for c in (0, 1) for b in tables}
        # epsilon for a leaf, indexed by the leaf colour and incoming bits.
        leaf = {(c, b): miss(smooth(tuple(int(t == c) for t in f)), b)
                for c in (0, 1) for b in tables}
        for child, b2 in product((0, 1), tables):
            s = smooth(tuple(int(f[x] == child)*b2[x] for x in idx))
            mass = smooth(tuple(p[child][x]*b2[x] for x in idx))
            shortage = mean(max(0, 1-z) for z in mass)
            extra = mean(max(0, z-1) for z in mass)
            next_loss = losses[child, b2]
            require(shortage == failure+next_loss+extra, "positive part identity")
            require(extra**2 <= h*delta**2, "child excess")
            for b1 in tables:
                epsilon = miss(s, b1)
                for root in (0, 1):
                    loss = losses[root, b1]
                    require(loss <= failure+next_loss+2*h*delta+h*h*epsilon,
                            "edge recurrence")
                    edge_cases += 1
                    if all(f[x] != root or not b1[x] for x in idx):
                        for colour in (0, 1):
                            require(1 <= 3*failure+4*h*delta
                                    + h*h*(epsilon+leaf[colour, b2]), "path sum")
                            path_cases += 1
    require((edge_cases, path_cases, shifts, positive) == (16384, 10368, 512, 4),
            "cyclic totals")
    return (f"cyclic_edges={edge_cases} paths={path_cases} "
            f"representative_shifts={shifts} positive_excess={positive}")


def ceil_root(number, exponent):
    if exponent == 1:
        return number
    high = 1 << ((number.bit_length()+exponent-1)//exponent)
    low = 0
    while high-low > 1:
        mid = (high+low)//2
        if mid**exponent < number:
            low = mid
        else:
            high = mid
    return high


def height_parameters(n, h, b):
    constant = (64*n)**(4*n)
    width = 16*constant**2*h*h
    index = ceil_root(4*b*width, n-1)
    # The square in the second case eliminates both square roots.
    if n == 2:
        side = (h-1)*(4*constant)**2*h*index**2
    else:
        side = ceil_root((h-1)**2*(4*constant)**2*h*index**3, 2)
    return constant, index, side


def check_height(n, h, b, m, constant, index, side):
    width = 16*constant**2*h*h
    require(12*n*(4*n)**((n-2)//2) <= (8*n)**(2*n), "decay constant")
    require((6*n*2**n*2**(n-1))**2*n <= (8*n)**(4*n), "volume factor")
    require(4*(8*n)**(6*n)*(1+n*2**n) <= constant**2, "local factor")
    delta = F(1, width*index)
    tau = F(1, index**n)
    eta = tau/(4*(h+1))
    require(b*tau <= delta/4, "union budget")
    require((h*constant)**2*delta*index <= F(1, 16), "local density")
    twice_k = 1 if n == 2 else 2
    shift = constant**2*h*F(h-1, side)**twice_k*index**(1+twice_k)
    require(shift <= F(1, 16), "local translation")
    require((h+1)*eta <= tau/4, "local errors")
    require(h*delta < F(1, 2) < 1-F(2*n*(h-1), side)-eta, "root cube")
    largest = 8*n*side+1
    half = m*(largest+8*n*side)
    step = largest+4*n*side
    require(step >= largest+3*n*side and m*step+side <= half, "cube inclusion")
    budget = (m+h*h)*(2*half)**n/eta
    u = (budget.numerator+budget.denominator-1)//budget.denominator
    require(F((2*half)**n*(comb(h, 2)+4*(m-1)), 8*u) <= eta, "total integral")


def heights():
    count = rejected = 0
    for n, h, b in product((2, 3, 4, 5, 8, 11), (2, 7, 100), (1, 5, 10**6)):
        c, index, side = height_parameters(n, h, b)
        for m in (b+1, b+10**9):
            check_height(n, h, b, m, c, index, side)
            count += 1
        rejected += rejects("union budget", check_height, n, h, b, b+1,
                            c, index-1, side)
        rejected += rejects("local translation", check_height, n, h, b, b+1,
                            c, index, side-1)
    # Two occurrences with common colour mask and common transitions.
    # Work pointwise before applying the averaging kernel. Each row of
    # any nonnegative kernel preserves this inequality by summation.
    groups = strict = 0
    for bits in product((0, 1), repeat=5):
        missing1, missing2, colour, bad1, bad2 = bits
        union = max(missing1, missing2)*colour*(1-max(bad1, bad2))
        separate = colour*(missing1*(1-bad1)+missing2*(1-bad2))
        require(union <= separate, "common child")
        strict += union < separate
        groups += 1
    require((count, rejected, groups, strict) == (108, 108, 32, 5), "height totals")
    return (f"height_schedules={count} shortened_values_rejected={rejected} "
            f"groupings={groups} strict={strict}")


def invalid_variants():
    tested = 0
    # Transposing a directed test loses information even if its symmetrization
    # is unchanged. Choosing the wrong factor can exceed the smaller degree.
    unit = ((1, 0), (0, 1))
    directed = ((0, 1), (0, 0))
    tested += rejects("ordered pair", check_factor, directed,
            tuple(zip(zip(*directed), unit)), True)
    wide = ((1, 1), (0, 0))
    tested += rejects("degree factor", check_factor, wide, tuple(zip(wide, unit)), True)
    tested += rejects("edge mass", step_law, (((0, 1, F(9, 8)),),))
    tested += rejects("genuine step", step_law, (((0, 0, F(1)),),))
    tested += rejects("unit rotation", diffusion, ((1, 2),))
    tested += rejects("distinct rotations", diffusion, QUARTERS[:3]+(QUARTERS[0],))

    # On a single edge a two-leaf star can fold but cannot embed. With
    # threshold one the root test could no longer certify an embedding.
    single = adjacency(2, [(0, 1)])
    parent = (0, 0)
    folded = bit_test(single, parent, [1, 2, 2], 1)
    require(folded and not injective(single, parent), "folded counterexample")
    tested += rejects("missing injective witness", check_witness, folded, False)
    # Raising the threshold beyond m breaks the claim of fewer than m
    # exceptional neighbours, even on a two-leaf star.
    tested += rejects("exceptional degree", bit_test, adjacency(3, [(0, 1), (0, 2)]),
            (0,), [1, 6], 3)

    # n=2, H=m=2, u=16, scale=256, J=512, K=65536.
    scalar(2, 2, 2, 16, 256, 512, 65536)
    tested += rejects("collision budget", scalar, 2, 2, 2, 16, 256, 512, 32768)
    tested += rejects("long-edge shift", scalar, 2, 2, 2, 16, 255, 512, 65536)
    tested += rejects("exceptional budget", scalar, 2, 2, 2, 8, 256, 512, 65536)
    require(tested == 11, "invalid variant total")
    return f"invalid_variants_rejected={tested}"


def main():
    if len(sys.argv) != 1:
        raise SystemExit("This check takes no arguments.")
    for run in (matrices, check_diffusion, trees, scalars, cyclic, heights, invalid_variants):
        print(run())
    print("Compact finite checks passed.")


if __name__ == "__main__":
    main()
