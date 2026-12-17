"""Independent exact graph examples for ERH sections 10–11.

Run with CPython 3.10+ and assertions enabled. No external packages.
The first example uses a directed graph with translated lanes and integer
routing. The second independently enumerates the six-site selector gadget
by constraint elimination and checks the two ways of first summing fields.
The program checks specific finite identities, not arbitrary wire simulation.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from functools import lru_cache
from math import factorial, prod

assert __debug__, "These checks need Python assertions."

# Role and mass order from the six-site inequality. The denominators
# of these masses are 93, and 480/l is integral for every numerator l.
edges = ("AC", "AM", "CM", "DN", "BC", "BN", "CN", "DM")
mass = (24, 12, 40, 48) * 2
tree = ("AC", "BC", "CM", "DM", "DN")  # joins A,B,C,D,M,N
routes_ab = ("ACB", "AMCB", "ACNB")
routes_cd = ("CMD", "CAMD", "CND", "CBND")
selectors = ((0, 0), (1, 2), (2, 1), (2, 1))
k = 3
histories = list(product(range(4), repeat=k))
route_edges = {
    path: tuple(edges.index(v + w if v + w in edges else w + v)
                for v, w in zip(path, path[1:]))
    for path in routes_ab + routes_cd
}
selector_cost = tuple(tuple(
    int(i in route_edges[routes_ab[r]]) +
    int(i in route_edges[routes_cd[s]]) + 2 * int(edges[i] in tree)
    for i in range(8)) for r, s in selectors)


def histogram(word):
    return tuple(word.count(i) for i in range(4))


def selector_widths(hist):
    return [sum(hist[i] * selector_cost[i][j] for i in range(4))
            for j in range(8)]


def widths(ab, cd, bias, word):
    """Reserve k low bit-pairs for a signed selector.
    Split the rest by whole bits among routes. The small bias changes
    which surviving layout wins without altering the input widths.
    """
    x = ab - k
    left = x * 5 // 18 + bias * (x // 50)
    right = x * 5 // 18 - bias * (x // 50)
    part_ab = [x - left - right, left, right]
    y = cd - k
    a = y // 2 + bias * (y // 64)
    b = y - a
    part_cd = [a - a // 6, a // 6, b - b // 6, b // 6]
    assert sum(part_ab) + k == ab and sum(part_cd) + k == cd
    out = selector_widths(histogram(word))
    for count, path in zip(part_ab + part_cd, routes_ab + routes_cd):
        assert count >= 0
        for i in route_edges[path]:
            out[i] += count
    return tuple(out)


def sq_even(s, r):
    a, b = divmod(s, r)
    return (r - b) * a * a + b * (a + 1) ** 2


def energy480(lengths):
    # Relative supply cost times 480, before dividing by p0.
    return sum((480 // v) * 93 * w * w for w, v in zip(lengths, mass))


# d = 2, three bases with separate colors. There are two oriented base
# arcs at each vertex, all active. Each displacement is (u,b,j,g) in
# GF(2)^5 x GF(2) x GF(2)^6 x GF(2), applied by XOR.
d = 2
tag_order = 64
K = 2 ** (2 * d + 1) * d
q = 3 * K // 4
n = 3 * K * tag_order * 2
n_new = n // K
next_degree = 2**16
translations = (
    ((7, 1, 3, 1), (19, 0, 11, 0)),
    ((2, 1, 9, 1), (21, 1, 6, 1)),
    ((26, 0, 21, 1), (31, 1, 2, 0)),
)
vertices = list(product(range(3), range(32), range(2),
                        range(tag_order), range(2)))
sites = list(product(range(3), range(tag_order), range(2)))


def across(v, slot):
    x, u, b, j, g = v
    a, t, z, h = translations[x][slot]
    return ((x + slot + 1) % 3, u ^ a, b ^ t, j ^ z, g ^ h)


def thick(v):
    return (v[1] >> v[0]) & 1


def pack(v):
    x, _, _, j, g = v
    return (x, j, g)


def bundle_ends(key):
    x, j, g, slot = key
    return ((x, j, g), pack(across((x, 0, 0, j, g), slot)))


def greedy_shifts():
    assert tag_order > 2 * d * ((d + 1) + (d + 1) ** 2)
    L = [{0, *(a[2] for a in translations[x])} for x in range(3)]
    phi = []
    for x in range(3):
        forbidden = set()
        for y, i in product(range(3), range(d)):
            z = (y + i + 1) % 3
            if x not in (y, z):
                continue
            other = y if x == z else z
            tag = translations[y][i][2]
            forbidden.update(tag ^ t for t in L[x])
            if other < x:
                forbidden.update(tag ^ a ^ b ^ phi[other]
                                 for a in L[x] for b in L[other])
        phi.append(min(set(range(tag_order)) - forbidden))
    return tuple(phi)


def assigned_bundle(v, phi):
    x, _, b, j, g = v
    return x, j ^ phi[x], g, b


def image(v, phi, layout):
    if thick(v):
        return pack(v)
    return bundle_ends(assigned_bundle(v, phi))[layout]


# Edges touching slots with zero width are retained as structural ports.
# This test uses deterministic asymmetric positive input widths. Each
# occurrence has one large width and one small width. Both are nonzero.
def heavy_ab(key):
    x, j, g, b = key
    return (x + (j >> 1) + b + g) % 2 == 0


@lru_cache(maxsize=512)
def max_energy(ab, cd, bias):
    # Every ordered-selector width vector is a convex combination of
    # these four. Squared energy is convex, and the input is unchanged.
    return max(energy480(widths(ab, cd, bias, (j,) * k)) for j in range(4))


def ledger():
    phi = greedy_shifts()
    grouped = defaultdict(list)
    thin_arcs = defaultdict(list)
    old = {}
    pattern = Counter()
    for v in vertices:
        for i in range(d):
            w = across(v, i)
            edge_id = v, i
            x, j, g = pack(v)
            key = x, j, g, i
            pattern[key, v[2], thick(v), thick(w)] += 1
            if thick(v) and thick(w):
                grouped[key].append(edge_id)
                base = 3 * (114688 if heavy_ab(key) else 64)
            else:
                c, other = (w, v) if thick(v) else (v, w)
                key = assigned_bundle(c, phi)
                thin_arcs[key].append((edge_id, c, other))
                base = 64 if heavy_ab(key) else 114688
            old[edge_id] = base + ((5 * v[1] + v[2] + j + g + i) % 11 - 5)
    assert len(pattern) == n_new * d * 8
    assert set(pattern.values()) == {K // 8}
    assert len(old) == n * d and len(grouped) == n_new * d
    assert set(grouped) == set(thin_arcs)
    assert {len(v) for v in grouped.values()} == {K // 4}
    assert {len(v) for v in thin_arcs.values()} == {q}

    # Use a global interval ledger. Each thick endpoint reads the same
    # interval of a concatenation. It can straddle two old-arc fields.
    seen = Counter()
    by_layout = [Counter(), Counter()]
    retained480 = [0, 0]
    assigned_positions = [defaultdict(set), defaultdict(set)]
    bad_individual = defaultdict(set)
    no_shift_collisions = 0
    port_slots = [Counter(), Counter()]
    packed = [0, 0]
    occurrences = crossing = unequal = 0
    input_rel = 0
    worst_ratio = 0, 1
    role_records = [Counter(), Counter()]
    carriers = Counter()
    for key, thick_list in grouped.items():
        A, B = bundle_ends(key)
        assert A != B
        assert sum(1 for e, c, _ in thin_arcs[key] if c == e[0]) == K // 2
        total = sum(old[e] for e in thick_list)
        field_starts = [0]
        for e in thick_list:
            v, i = e
            assert (pack(v), pack(across(v, i))) == (A, B)
            for layout in range(2):
                assigned_positions[layout][v].add(A)
                assigned_positions[layout][across(v, i)].add(B)
            field_starts.append(field_starts[-1] + old[e])
        base, rem = divmod(total, q)
        stop = 0
        for part, (edge_id, C, D) in enumerate(thin_arcs[key]):
            v, i = edge_id
            ab = base + int(part < rem)
            cd = old[edge_id]
            start, stop = stop, stop + ab
            pieces = 0
            for e, first, last in zip(thick_list, field_starts, field_starts[1:]):
                length = max(0, min(last, stop) - max(first, start))
                seen[e] += length
                pieces += int(length > 0)
            crossing += int(pieces > 1)
            seen[edge_id] += cd
            input_rel += 3 * ab * ab + cd * cd
            word = histories[(v[1] + 7 * v[2] + 3 * v[3] + 11 * i) % len(histories)]
            costs = widths(ab, cd, 1 if i == 0 else -1, word)
            energy = max_energy(ab, cd, 1 if i == 0 else -1)
            assert energy480(costs) <= energy
            before = 480 * (3 * ab * ab + cd * cd)
            assert 25 * energy < 49 * before
            if energy * worst_ratio[1] > before * worst_ratio[0]:
                worst_ratio = energy, before
            first_energy = energy480(costs[4:])
            second_energy = energy480(costs[:4])
            winner = int(first_energy > second_energy)
            # A tempting but invalid shortcut would move a position to a
            # different image at a different incidence of that position.
            for end in (C, D):
                bad_individual[end].add(image(end, phi, winner))
            unequal += int(first_energy != second_energy)
            for layout in range(2):
                moved_C = image(C, phi, layout)
                moved_D = image(D, phi, layout)
                assert moved_C == (A, B)[layout]
                assert len({A, B, moved_D}) == 3
                assigned_positions[layout][C].add(moved_C)
                assigned_positions[layout][D].add(moved_D)
                no = (0, 0, 0)
                no_shift_collisions += int(image(D, no, layout) in
                                          bundle_ends(assigned_bundle(C, no)))
                for role, site in enumerate((A, B, moved_D)):
                    by_layout[layout][role, site] += 1
                role_records[layout][moved_D, bool(thick(D))] += 1
                M, N = ((A, moved_D), (moved_D, B))[layout]
                pos = dict(A=A, B=B, C=moved_C, D=moved_D, M=M, N=N)
                for r, (u, w) in enumerate(edges):
                    a, b = pos[u], pos[w]
                    if (r // 4) == layout:
                        assert a == b
                        continue
                    assert a != b
                    # Count structural slots even if a subfield is empty.
                    slots = (next_degree * mass[r]) // (K * d * 93)
                    assert (64 * slots * K * d * 93 >=
                            63 * next_degree * mass[r])
                    port_slots[layout][a, "out"] += slots
                    port_slots[layout][b, "in"] += slots
                    packed[layout] += sq_even(costs[r], slots)
                    # Relative-to-g=0 port ID excludes position g. Verify
                    # corresponding translated copies have their carriers.
                    port = (v[:4], i, layout, r, a[:2], b[:2], a[2] ^ b[2])
                    carriers[port] += 1
                retained480[layout] += (first_energy, second_energy)[layout]
            occurrences += 1
        assert stop == total
    assert set(carriers.values()) == {2}
    assert occurrences == n_new * d * q
    assert seen == old
    assert crossing > 0 and unequal > 0
    for i in range(2):
        assert len(assigned_positions[i]) == n
        assert all(len(images) == 1 for images in assigned_positions[i].values())
        for v in vertices:
            v2 = (*v[:-1], v[-1] ^ 1)
            dest = next(iter(assigned_positions[i][v]))
            assert assigned_positions[i][v2] == {(*dest[:-1], dest[-1] ^ 1)}
        assert len(by_layout[i]) == 3 * n_new
        assert set(by_layout[i].values()) == {d * q}
        for pos in sites:
            assert role_records[i][pos, True] == d * K // 2
            assert role_records[i][pos, False] == d * K // 4
        assert len(port_slots[i]) == 2 * n_new
        assert len(set(port_slots[i].values())) == 1
        assert max(port_slots[i].values()) <= next_degree
        deficit = next_degree - max(port_slots[i].values())
        for x, j, g in sites:
            port_slots[i][(x, j, g), "out"] += deficit
            port_slots[i][(x, (j + 1) % tag_order, g), "in"] += deficit
        assert set(port_slots[i].values()) == {next_degree}
    bad_count = sum(len(images) > 1 for images in bad_individual.values())
    assert bad_count and no_shift_collisions

    # All of the following comparisons are exact over the integers.
    old_rel = sum(t * t for t in old.values())
    assert 4 * input_rel <= 4 * old_rel + 3 * occurrences
    keep = min(range(2), key=lambda i: retained480[i])
    assert 2 * retained480[keep] <= sum(retained480)
    after = packed[keep] * n_new * next_degree
    before = n * d * old_rel
    # The stated parameters J'=49/25 and delta=1/64 give this rho.
    assert 2 * 25 * 63 * after < 49 * 64 * before
    # Certify the same strict bound uniformly over all local histories.
    # Before the first rounding all maxima are computed exactly. For the
    # second rounding, use the smallest surviving mass ratio and <=r/4
    # excess for evenly dividing a bundle into r slots.
    R = sum(next_degree * v // (K * d * 93) for v in mass[:4])
    ratio = max(Fraction(next_degree * v, K * d * 93 * (next_degree * v // (K * d * 93)))
                for v in mass[:4])
    worst = (Fraction(n * d * input_rel, 2) * Fraction(*worst_ratio) * ratio +
             Fraction(occurrences * R * n_new * next_degree, 4)) / before
    assert Fraction(after, before) <= worst < Fraction(49 * 64, 2 * 25 * 63)
    print("d, K_d, tag order, phi, old sites, new sites",
          d, K, tag_order, phi, n, n_new)
    print("directed arcs, total old bits, paired occurrences, crossing parts",
          len(old), sum(old.values()), occurrences, crossing)
    print("roles A,B,D* per new site", d * q, d * q, d * q)
    print("slots per type", tuple(next_degree * v // (K * d * 93) for v in mass[:4]))
    print("maximum energy ratio over all histograms before choosing layout", Fraction(*worst_ratio), "< 49/25")
    print("retained costs times 480*p0", retained480, "winner", keep)
    print("padded slots per side, final degree, energies, ratio", deficit, next_degree, before, after,
          Fraction(after, before))
    print("upper bound on final ratio over all histograms", worst)
    print("negative controls, tag collisions without shift, "
          "inconsistent images with per-occurrence choices",
          no_shift_collisions, bad_count)


def make_factor(vertex, broken=False):
    """Sparse table at one vertex. Each edge has two data pins, with
    unused pins fixed to zero, and each tree edge carries the digit.
    These padded wires implement one selector-bit test for all routings.
    """
    incident = tuple(e for e in edges if vertex in e)
    broadcast = set(tree) - ({"BC"} if broken else set())
    labels = tuple(e for e in incident if e in broadcast)
    fields = (tuple("wire" + e for e in incident) +
              tuple("label" + e for e in labels) +
              (("term",) if vertex == "A" else ()) +
              ((vertex,) if vertex in "ABCD" else ()))
    table = Counter()
    for digit, (r, s) in enumerate(selectors):
        u_path, v_path = routes_ab[r], routes_cd[s]
        ux = range(2) if vertex in u_path else (0,)
        vx = range(2) if vertex in v_path else (0,)
        for u, v in product(ux, vx):
            if vertex == "A" and digit < 2 and u != digit:
                continue
            if vertex == "C" and digit >= 2 and v != 1:
                continue
            wires = tuple(
                (u * int(edges.index(e) in route_edges[u_path]),
                 v * int(edges.index(e) in route_edges[v_path]))
                for e in incident)
            row = wires + (digit,) * len(labels)
            if vertex == "A":
                row += (digit,)
            if vertex in "ABCD":
                row += (u if vertex in "AB" else v,)
            table[row] += -1 if vertex == "C" and digit == 3 else 1
    return fields, table


def contract(f1, f2):
    """Join on every common pin and sum its values out immediately."""
    (vx, tx), (vy, ty) = f1, f2
    both = sorted(set(vx) & set(vy))
    left = tuple(v for v in vx if v not in both)
    right = tuple(v for v in vy if v not in both)
    assert len(set(left + right)) == len(left + right)
    def take(variables, row, keys):
        return tuple(row[variables.index(x)] for x in keys)
    buckets = defaultdict(list)
    for row, val in ty.items():
        buckets[take(vy, row, both)].append((take(vy, row, right), val))
    result = Counter()
    for row, val in tx.items():
        head = take(vx, row, left)
        for tail, other in buckets[take(vx, row, both)]:
            result[head + tail] += val * other
    return left + right, result


def six_site(layout, broken=False):
    # Sum first within the groups specified by the layout, then contract
    # the three sites. This tests the integer cancellation after grouping.
    groups = (("ACM", "DN", "B"), ("BCN", "DM", "A"))[layout]
    f = [make_factor(v, broken) for v in "".join(groups)]
    g = contract(contract(f[0], f[1]), f[2])
    h = contract(f[3], f[4])
    fields, result = contract(contract(g, h), f[5])
    assert sorted(fields) == sorted(("term", "A", "B", "C", "D"))
    ix = [fields.index(s) for s in ("term", "A", "B", "C", "D")]
    return Counter({tuple(key[i] for i in ix): value
                    for key, value in result.items()})


def selectors_test():
    inputs = list(product(range(2), repeat=4))
    layout_tables = [six_site(i) for i in range(2)]
    dropped = [six_site(i, True) for i in range(2)]
    missing = 0
    for pin in inputs:
        a, b, c, d_bit = pin
        for j, factor in enumerate((1 - a, a, c, -c)):
            key = (j,) + pin
            expected = factor * int(a == b and c == d_bit)
            assert all(t[key] == expected for t in layout_tables)
            missing += int(any(t[key] != expected for t in dropped))
    assert missing
    hist = defaultdict(list)
    for word in histories:
        h = histogram(word)
        hist[h].append(word)
        for i in range(8):
            assert selector_widths(h)[i] == sum(selector_cost[j][i] for j in word)
    for h, words in hist.items():
        assert len(words) * prod(factorial(x) for x in h) == factorial(k)
    per_hist = 0
    altered_sign = altered_order = 0
    for row in product(inputs, repeat=k):
        expected = int(all(a == b and c == d_bit for a, b, c, d_bit in row))
        def entry(table, w):
            return prod(table[(j,) + pin] for pin, j in zip(row, w))
        answer = wrong_sign = wrong_order = 0
        for h, words in hist.items():
            one = [entry(table, words[0]) for table in layout_tables]
            assert one[0] == one[1]
            # Every ordered selector occurs once. Retaining just its
            # canonical order with the multinomial weight need not work.
            wrong_order += len(words) * one[0]
            cost = selector_widths(h)
            selected = int(energy480(cost[4:]) > energy480(cost[:4]))
            amounts = [entry(layout_tables[selected], word) for word in words]
            answer += sum(amounts)
            wrong_sign += sum(abs(x) for x in amounts)
            per_hist += 1
        assert answer == expected
        altered_order += int(wrong_order != expected)
        altered_sign += int(wrong_sign != expected)
    assert altered_order and altered_sign
    print("selector orders, histograms, k-slot boundary rows, histogram checks",
          len(histories), len(hist), len(inputs) ** k, per_hist)
    print("negative controls, broken broadcast, canonical order, dropped signs",
          missing, altered_order, altered_sign)


if __name__ == "__main__":
    selectors_test()
    ledger()

