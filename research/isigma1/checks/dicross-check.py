"""Small exact tests of the wiring and signed sums in the plane argument.

Each control deliberately changes a rule. No asymptotic conclusion is inferred.
Run with CPython and -B, no third-party packages required.
"""

from itertools import product, permutations


def report(label, good, control):
    assert good and 0 < control <= good
    print(f"{label}  {good} tests passed, {control} failures with altered rule")


def shared_rails():
    # All subsets of borrowers. The owner is an arbitrary signed matrix,
    # not an identity. External endpoints must remain independent.
    good = bad = 0
    for q in (1, 2, 4):
        L = 3 * q
        for owner in range(q):
            for flags in product((0, 1), repeat=q):
                if flags[owner]:
                    continue
                events = [i for i in range(q) if i == owner or flags[i]]
                k = events.index(owner)
                # Use twice the coordinates to allow half-integral centers.
                prev, cost = -2 * L, 0
                for i in events:
                    center = 3 * (2 * i + 1 - q)
                    span = 2 * flags[i]
                    assert center - span > prev
                    cost += center - span - prev
                    prev = center + span
                cost += 2 * L - prev
                assert cost == 2 * (2 * L - 2 * sum(flags))
                for a, b in product((0, 1), repeat=2):
                    pairs = []
                    for internal in product((0, 1), repeat=len(events)-1):
                        x = (a,) + internal + (b,)
                        if all(x[j] == x[j+1] for j in range(len(events)) if j != k):
                            pairs.append((x[k], x[k+1]))
                    assert pairs == [(a, b)]
                    for mat in product((-1, 0, 1), repeat=4):
                        expected = mat[2*a+b]
                        got = sum(mat[2*u+v] for u, v in pairs)
                        assert got == expected
                        wrong = sum(mat[2*u+v] for u, v in pairs if u == v)
                        bad += wrong != expected
                        good += 1
    report("rail events", good, bad)


def split(order, factor, width, lo, hi, local):
    if hi == lo + 1:
        assert all(factor[i] == lo for i in order)
        return True
    mid = (lo + hi) // 2
    for a, b in ((lo, mid), (mid, hi)):
        lists = [[] for _ in range(width)]
        rank = 0
        for j in range(0, len(order), width):
            if local:
                rank = 0
            used = set()
            for i in order[j:j+width]:
                if a <= factor[i] < b:
                    slot = rank % width
                    rank += 1
                    assert slot not in used
                    used.add(slot)
                    lists[slot].append(i)
        n = len(order) // (2 * width)
        if any(len(row) != n for row in lists):
            return False
        # Fix any matching. Reverse alternate positions to test reordering.
        for slot in range(1, width, 2):
            lists[slot].reverse()
        new = tuple(lists[slot][u] for u in range(n) for slot in range(width))
        assert sorted(new) == sorted(i for i in order if a <= factor[i] < b)
        if not split(new, factor, width, a, b, local):
            return False
    return True


def intervals():
    good = bad = 0
    for factors, width in ((2, 2), (2, 4), (4, 2)):
        for labels in sorted(set(permutations(tuple(range(factors)) * (8//factors)))):
            args = (tuple(range(8)), labels, width, 0, factors)
            assert split(*args, False)
            bad += not split(*args, True)
            good += 1
    report("interval splits", good, bad)


def radix_pass(records, bit, reverse_ties):
    # Tiny blocks of four records with packs of two records.
    # All original dummies are kept. Padding is canonical.
    packs = []
    for i in range(0, len(records), 4):
        block = records[i:i+4]
        block += [None] * (4 - len(block))
        raw = []
        for digit in (0, 1):
            run = [x for x in block if x is not None and ((x[0] >> bit) & 1) == digit]
            raw.extend(run)
            raw.extend([None] * (len(run) % 2))
        assert len(raw) + block.count(None) <= 6
        raw.extend([None] * (6 - len(raw)))
        for j in (0, 2, 4):
            pack = raw[j:j+2]
            digits = {(x[0] >> bit) & 1 for x in pack if x is not None}
            assert len(digits) <= 1
            packs.append((min(digits, default=2), len(packs), pack))
    packs.sort(key=lambda row: (row[0], -row[1] if reverse_ties else row[1]))
    return [x for _, _, pack in packs for x in pack]


def radix():
    good = bad = 0
    for items in product((None, 0, 1, 2, 3), repeat=6):
        rec = [(v, i) if v is not None else None for i, v in enumerate(items)]
        expected = sorted(x for x in rec if x is not None)
        first = radix_pass(rec, 0, False)
        second = radix_pass(first, 1, False)
        assert [x for x in second if x is not None] == expected
        wrong = radix_pass(first, 1, True)
        bad += [x for x in wrong if x is not None] != expected
        good += 1
    report("stable packed radix", good, bad)


def signed_digits():
    # Each entry of this 2x2 table is a sum of three ternary entries.
    # Multiplication by 4 clears all dyadic denominators.
    good = bad = 0
    for cols in product(range(-3, 4), repeat=4):
        # Two equal selectors and one further selector. Each chooses one
        # side of a rail tensor and a power. The sign is in the table.
        for i in range(2):
            selectors = [(i, -2), (i, -2), (1-i, 1)]
            expected = sum((1 << (e+2))*cols[2*i+j] for j, e in selectors)
            computed = wrong = 0
            for level in range(2):
                plane = tuple(((n>0)-(n<0))*((abs(n) >> level)&1) for n in cols)
                for j, e in selectors:
                    coefficient = 1 << (e+2+level)
                    computed += coefficient * plane[2*i+j]
                    wrong += coefficient * plane[2*i+j]**2
            assert computed == expected
            bad += wrong != expected
            good += 1
    report("signed digits and shifts", good, bad)


if __name__ == "__main__":
    shared_rails()
    intervals()
    radix()
    signed_digits()
