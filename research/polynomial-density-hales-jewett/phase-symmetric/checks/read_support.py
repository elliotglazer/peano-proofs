"""PS-T01. Exact orbit and endpoint controls for the largest-set rule."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial


def check(value, detail):
    if not value:
        raise ValueError(detail)


def subgroups(d):
    perms = tuple(permutations(range(d)))
    index = {p: i for i, p in enumerate(perms)}
    mult = [[index[tuple(x[j] for j in y)] for y in perms] for x in perms]
    groups = [frozenset([0])]
    for group in groups:
        for a in range(len(perms)):
            if a in group:
                continue
            ext = set(group)
            queue = [a]
            for b in queue:
                if b not in ext:
                    ext.add(b)
                    queue.extend(mult[b][c] for c in tuple(ext))
                    queue.extend(mult[c][b] for c in tuple(ext))
            if ext not in groups:
                groups.append(frozenset(ext))
    return [tuple(perms[i] for i in sorted(g)) for g in groups]


def orbits(d, n, group):
    tally = Counter()
    for x in product(range(n), repeat=d):
        if min(tuple(x[i] for i in p) for p in group) == x:
            tally[sum(1 << i for i in set(x))] += 1
    return tally


def size(x):
    return bin(x).count("1")


def count_orbits():
    total = comparisons = duplicate = 0
    for d in (2, 3, 4):
        n = 5
        groups = subgroups(d)
        check(len(groups) == {2: 2, 3: 6, 4: 30}[d], "subgroup generation")
        for group in groups:
            tally = orbits(d, n, group)
            total += 1
            for w in tally.values():
                duplicate += int(w > 1)
            N = [sum(w for m, w in tally.items() if m < 1 << s) for s in range(n + 1)]
            for mask in range(1 << n):
                u = size(mask)
                check(sum(w for a, w in tally.items() if a & mask == a) == N[u], "counts")
                check(u**d <= factorial(d) * N[u] and N[u] <= u**d, "orbit bounds")
            for t in range(1, n + 1):
                for u in range(t):
                    check(t * N[u] <= u * N[t], "overlap")
                    comparisons += 1
    check(duplicate, "did not distinguish orbit and support")
    print("groups=%d, overlap comparisons=%d, supports with multiple bits=%d"
          % (total, comparisons, duplicate))


def cube(n):
    # Symmetric square, including loops, indexed i <= j.
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    masks = [sum(1 << p for p, (i, j) in enumerate(pairs)
                 if b >> i & 1 and b >> j & 1) for b in range(1 << n)]
    records = []
    for x in range(1 << len(pairs)):
        cliques = [b for b, m in enumerate(masks) if x & m in (0, m)]
        largest = max(map(size, cliques))
        top = [b for b in cliques if size(b) == largest]
        records.append((largest, top[0] if len(top) == 1 else -1, cliques))
    return pairs, masks, records


def endpoints(n):
    pairs, masks, records = cube(n)
    trials, total, failures, ties, impossible = 0, 0, 0, 0, 0
    adverse = None
    for k in range(2, n + 1):
        ambient = Fraction(sum(h >= k for h, _, _ in records), len(records))
        for b, mask in enumerate(masks):
            if not b:
                continue
            v = size(b)
            t = max(v, k)
            upper = Fraction(0)
            for l in range(t):
                choices = comb(v, l) * comb(n-v, t-l)
                check(choices <= n**(2 * (t-l)), "competitor bound")
                upper += Fraction(2 * choices, 1 << (t*(t+1)//2 - l*(l+1)//2))
            counts = [0, 0]
            for z in range(len(records)):
                if z & mask:
                    continue
                for bit in range(2):
                    x = z + bit * mask
                    h, choice, cliques = records[x]
                    miss = h >= k if v < k else choice != b
                    alternate = any(c != b and size(c) == t for c in cliques)
                    check(miss == alternate, "same-size witness criterion")
                    total += 1
                    counts[bit] += int(miss)
                    failures += int(miss)
                    ties += int(v >= k and h == t and choice == -1)
                    if v >= k and not miss:
                        check(x & masks[choice] == bit * masks[choice], "read bit")
                        check(x & ~masks[choice] == z, "read exterior")
            check(counts[0] == counts[1], "orientation symmetry")
            q = Fraction(counts[0], 1 << (len(pairs)-size(mask)))
            check(q <= upper, (n, k, b, q, upper))
            if v == n:
                check(q == 0, "full word")
            if v == k-1 and q > ambient:
                impossible += 1
                if adverse is None:
                    adverse = (k, q, ambient)
            trials += 1
    check(ties and impossible, "negative controls")
    print("n=%d, support tests=%d, endpoints=%d, misses=%d, ties=%d"
          % (n, trials, total, failures, ties))
    print("  conditional > ambient in %d tests, first K=%d: %s > %s"
          % ((impossible,) + adverse))


if __name__ == "__main__":
    count_orbits()
    for num_sites in (3, 4, 5):
        endpoints(num_sites)
