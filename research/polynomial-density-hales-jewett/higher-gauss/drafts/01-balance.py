"""HG-C02. Exhaustive small additive groups, grouping and puncture tests."""
from itertools import product
from math import lcm, prod
import sys


def check(c, label):
    if not c:
        raise AssertionError(label)


def add(x, y, moduli):
    return tuple((a+b) % m for a, b, m in zip(x, y, moduli))


def elements(moduli):
    return tuple(product(*(range(m) for m in moduli)))


def subgroups(moduli):
    ambient = elements(moduli)
    zero = ambient[0]
    line = {}
    for x in ambient:
        u = zero
        block = [u]
        while True:
            u = add(u, x, moduli)
            if u == zero:
                break
            block.append(u)
        line[x] = block
    table = {(x, y): add(x, y, moduli) for x in ambient for y in ambient}
    known = {frozenset((zero,))}
    pending = list(known)
    while pending:
        h = pending.pop()
        yield h
        tested = set(h)
        for x in ambient:
            if x not in tested:
                enlarged = frozenset(table[y, z] for y in h for z in line[x])
                if enlarged not in known:
                    known.add(enlarged)
                    pending.append(enlarged)
                tested.update(enlarged)


def annihilator(h, moduli):
    m = lcm(*moduli)
    scales = [m//q for q in moduli]
    return frozenset(y for y in elements(moduli)
                     if all(sum(a*b*d for a, b, d in zip(x, y, scales)) % m == 0
                            for x in h))


def support(x, slots):
    return sum(1 << i for i, slot in enumerate(slots) if any(x[j] for j in slot))


def overlaps(h, slots):
    members = [(x, support(x, slots)) for x in h]
    for j, (x, a) in enumerate(members):
        for y, b in members[:j+1]:
            c = a & b
            if c and c & (c-1) == 0 and all(x[k] == y[k] for k in slots[c.bit_length()-1]):
                return True
    return False


def systems(moduli, slots):
    n = len(slots)
    check(sorted(k for slot in slots for k in slot) == list(range(len(moduli))), "slot partition")
    full = (1 << n)-1
    ambient = prod(moduli)
    supp = {x: support(x, slots) for x in elements(moduli)}
    sizes = [prod(moduli[j] for j in slot) for slot in slots]
    all_groups = set(subgroups(moduli))
    ov = {h: overlaps(h, slots) for h in all_groups}
    good, nodiv, split = [], [], 0
    for h in all_groups:
        d = annihilator(h, moduli)
        check(d in all_groups and len(h)*len(d) == ambient, "annihilator size")
        balanced = not (ov[h] or ov[d])
        if not ov[h]:
            check(len(h)**2 <= ambient and (len(h)**2 == ambient) == balanced,
                  "46.3 order equality")
            bound = prod(len({tuple(x[k] for k in slot) for x in h}) for slot in slots)
            check(len(h)**2 <= bound, "46.4 increments on subgroups")
        direct, zero_full = True, True
        for i, slot in enumerate(slots):
            bit = 1 << i
            for a in range(1 << n):
                if a & bit:
                    continue
                b = full ^ a ^ bit
                va = {tuple(x[k] for k in slot) for x in h if not supp[x] & b}
                vb = {tuple(x[k] for k in slot) for x in h if not supp[x] & a}
                direct &= (len(va & vb) == 1 and len(va)*len(vb) == sizes[i])
                zero_full &= len(va) in (1, sizes[i])
        check(direct == balanced, "46.3 direct sum criterion")
        if not balanced:
            continue
        good.append(h)
        if zero_full:
            nodiv.append(h)
        else:
            split += 1
        for a in range(1 << n):
            idx = [k for i, slot in enumerate(slots) if a & (1 << i) for k in slot]
            sub = [x for x in h if not supp[x] & (full ^ a)]
            image = {tuple(x[k] for k in idx) for x in h}
            check(len(sub) * len(image) == prod(moduli[i] for i in idx), "46.4 projection")
        if zero_full:
            basis = []
            previous = 1
            for i in range(n):
                idx = [k for slot in slots[:i+1] for k in slot]
                image = {tuple(x[j] for j in idx) for x in h}
                if len(image) > previous:
                    check(len(image) == previous * sizes[i], "54.1 full prefix")
                    basis.append(i)
                previous = len(image)
            def isbasis(indices):
                idx = [k for i in indices for k in slots[i]]
                return len({tuple(x[k] for k in idx) for x in h}) == len(h) == prod(moduli[k] for k in idx)
            left = set(basis)
            right = set(range(n)) - left
            check(isbasis(left) and isbasis(right), "54.1 complementary information")
            for i in left:
                for j in right:
                    swap = isbasis((left - {i}) | {j})
                    opposite = isbasis((right - {j}) | {i})
                    check(swap == opposite, "54.1 transpose sparsity")
                    if swap:
                        check(sizes[i] == sizes[j], "54.1 size on edge")
    desc = "/".join("x".join(str(moduli[j]) for j in s) for s in slots)
    print("H=%s groups=%d balanced=%d split=%d" % (desc, len(all_groups), len(good), split))
    return good


def root_graph(p):
    # O = J-I on four binary coordinates. Over F3 take the reflection
    # in (1,1,-1,-1), which is not perpendicular to itself.
    if p == 2:
        v = (1,)*4
    else:
        v = (1, 1, -1, -1)
    by_root = [[] for _ in range(p)]
    for x in elements([p]*4):
        a = sum(u*w for u, w in zip(v, x))
        factor = 1 if p == 2 else (-2 * pow(4, -1, p))
        y = tuple((u+factor*a*w) % p for u, w in zip(x, v))
        by_root[x[0]].append(x[1:]+y)
    root_zero = by_root[0]
    check(len(set(sum(by_root, []))) == p**4, "punctured root determined")
    for rows in by_root:
        for w in rows:
            check(all((sum(u*z for u, z in zip(k[:3], w[:3])) -
                       sum(u*z for u, z in zip(k[3:], w[3:]))) % p == 0
                      for k in root_zero), "signed child space")
    return by_root


def lifting(p):
    root = root_graph(p)
    oldslots = [(0,), (1,)]
    slots = [(k,) for k in range(8)]
    sign_failure = False
    def lift(h, mode):
        group = set()
        for a, b in h:
            for row in root[a]:
                # For a dual child frequency eta inducing root value a,
                # (-a,eta) is in signed C, so negate the first three entries.
                s = [1]*7 if mode == "primal" else [-1]*3 + [1]*4
                if mode == "wrong":
                    s = [-u for u in s]
                group.add(tuple(v*w % p for v, w in zip(row, s)) + (b,))
        return frozenset(group)
    count = 0
    for h in subgroups([p]*2):
        d = annihilator(h, [p]*2)
        a, b = lift(h, "primal"), lift(d, "dual")
        check(len(a)*len(b) == p**8, "lift cardinality")
        for x in a:
            check(all(sum(i*j for i, j in zip(x, y)) % p == 0 for y in b), "53.4 signed dual")
        check(overlaps(h, oldslots) == overlaps(a, slots), "53.4 primal overlaps")
        check(overlaps(d, oldslots) == overlaps(b, slots), "53.4 dual overlaps")
        sign_failure |= b != lift(d, "wrong")
        count += 1
    check(sign_failure == (p != 2), "53.4 sign mutation")
    print("puncture p=%d child_count=7 tested_old_groups=%d" % (p, count))


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("usage: python3 -I -B checks/balance.py")
    s3 = [(0,), (1,), (2,)]
    systems([2, 2, 4], s3)
    systems([4, 4, 3], s3)
    check(len(systems([4, 4], s3[:2])) == 2, "cyclic automorphisms")
    check(not systems([4, 2, 2], [(0,), (1, 2)]), "same order unequal structure")
    check(len(systems([2]*4, [(0, 1), (2,), (3,)])) == 6, "split role")
    check(len(systems([3]*4, [(0,), (1,), (2,), (3,)])) > 0, "ternary chart")
    graphs = systems([2]*6, [(0, 1, 2), (3,), (4,), (5,)])
    for k, expected in enumerate([168, 24, 4, 1]):
        observed = sum(all((v+v) in h for v in elements([2]*k+[1]*(3-k))) for h in graphs)
        check(observed == expected, "54.3 pointwise stabilizers")
        print("binary independent summand=%d fixed graphs=%d" % (k, observed))
    check(len(graphs) > 1, "singleton automorphism mutation")
    for prime in (2, 3):
        lifting(prime)
    print("HG-C02 PASS including altered graph count, group type and root sign")
