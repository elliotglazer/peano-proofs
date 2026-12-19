"""Two finite transvection fusion calculations. Standard library only."""
from collections import Counter
from itertools import combinations
import sys


def require(test, msg):
    if not test:
        raise ValueError(msg)


def reject(f, msg):
    try:
        f()
    except ValueError as exc:
        require(str(exc) == msg, "wrong rejection")
    else:
        raise ValueError("accepted corrupt data")


def pair(rows):
    # 2^(n*n) bits are not used. Each input is a tuple of n row masks.
    return sum(x << (8*i) for i, x in enumerate(rows))


def outer(u, v):
    return pair([v if u >> i & 1 else 0 for i in range(8)])


def dual(v):
    return ((v & 15) << 4) | (v >> 4)


def mult(u, v):
    """u J v on packed binary 8-by-8 matrices."""
    z = 0
    while u:
        i = (u & -u).bit_length() - 1
        z ^= ((v >> (8*((i & 7) ^ 4))) & 255) << (i & ~7)
        u &= u-1
    return z


def rank(u):
    piv = [0]*9
    while u:
        v = u & 255
        u >>= 8
        while v:
            j = v.bit_length()
            if piv[j]:
                v ^= piv[j]
            else:
                piv[j] = v
                break
    return sum(bool(v) for v in piv)


def bsylow():
    # Standard x is represented by the symmetric matrix I_11 = 1.
    # Here matrix u represents the group element 1+uJ.
    g = [outer(1 << i, 1 << j) ^ (outer(1 << j, 1 << i) if i != j else 0)
         for i in range(4) for j in range(i, 4)]
    g.extend(outer(1 << i, 1 << (j+4)) ^ outer(1 << (j+4), 1 << i)
             for i in range(4) for j in range(i+1, 4))
    s = [0]
    for a in g:
        s += [u ^ a ^ mult(u, a) for u in s]
    require(len(set(s)) == len(s) == 65536, "wrong binary Sylow")
    return s


def kind(u):
    # The diagonal vector z is used only to give stable names to orbits.
    z = sum(((u >> (9*i)) & 1) << i for i in range(8))
    return rank(u), rank(u ^ 1), {0: 1, 1: 2}.get(z, 0)


def binclasses():
    sylow = bsylow()
    roots = Counter(mult(u, u) for u in sylow)
    # h -> h^2 in the above coordinates equals uJu.
    invol = {u for u in sylow if mult(u, u) == 0}
    require(len(invol) == 3840, "binary involutions")
    directions = [2, 4, 8, 32, 64, 128, 6, 10, 12, 1, 3]
    act = []
    for v in directions:
        # w = v^t J u. Conjugation adds v w^t + w v^t + (w^t J v) v v^t.
        idx = [8*i for i in range(8) if dual(v) >> i & 1]
        delta = [outer(v, w) ^ outer(w, v) ^
                 (outer(v, v) if (dual(v) & w).bit_count() & 1 else 0)
                 for w in range(256)]
        act.append((idx, delta))
    orbits = {}
    seen = set()
    for u in sorted(invol):
        if u in seen:
            continue
        q = [u]
        seen.add(u)
        for a in q:
            for idx, delta in act:
                w = (a >> idx[0]) & 255
                if len(idx) == 2:
                    w ^= (a >> idx[1]) & 255
                b = a ^ delta[w]
                if b not in seen:
                    q.append(b)
                    seen.add(b)
        t = kind(u)
        require(t not in orbits and all(kind(a) == t for a in q), "binary labels")
        orbits[t] = q
    require((len(orbits), len(seen)) == (16, 104960), "binary coverage")
    kinds = sorted(orbits)
    lists = [orbits[t] for t in kinds]
    label = {u: i for i, a in enumerate(lists) for u in a}
    require(label[0] == 0 and label[1] == 1, "identity and axis")
    allowed = [i for i, a in enumerate(lists)
               if i > 1 and all(u not in roots for u in a)]
    require(1 not in roots, "axis square")
    print("Sp8 binary |S|=65536 |{u in S : u^2=1}|=3840")
    for i, t in enumerate(kinds):
        print("  orbit", i, "label", t, "length", len(lists[i]),
              "square" if any(u in roots for u in lists[i]) else "nonsquare")
    return lists, label, allowed


def pattern(counts, support):
    c = Counter()
    for t, v in counts.items():
        c[tuple(a in support for a in t)] += v
    return c


def reverse(c):
    return Counter({(a, d, b, e): v for (a, b, d, e), v in c.items()})


def bincheck():
    lists, label, allowed = binclasses()
    require(allowed == [2, 3, 8, 9, 10, 11, 12], "surviving binary orbits")
    counts = {}
    for i in allowed:
        y = min(lists[i])
        c = Counter()
        for u in label:
            r = mult(u, y)
            if r == mult(y, u):
                v = u ^ y ^ r
                c[(label[u], label[u ^ 1], label[v], label[v ^ 1])] += 1
        counts[i] = c

    def consistent(support):
        f = {i: pattern(counts[i], set(support) | {1}) for i in support}
        for i in support:
            require(any(len(lists[i]) == len(lists[j]) and f[j] == reverse(f[i])
                        for j in support), "no reversed pair")

    survivors = []
    for k in range(1, len(allowed)+1):
        for choice in combinations(allowed, k):
            try:
                consistent(choice)
            except ValueError as exc:
                if str(exc) != "no reversed pair":
                    raise
            else:
                survivors.append(choice)
    reject(lambda: consistent((2, 3)), "no reversed pair")
    require(survivors == [(2,), (3,), (9,), (2, 9), (3, 9)], "binary reversal")
    print("Sp8 nonempty supports tested 127, survivors", survivors)
    print("Sp8 rejected simultaneous support (2,3)")


# Elements of F4 are 0,1,w,w^2 with w^2=w+1.
def times(a, row):
    if a < 2:
        return row if a else 0
    lo, hi = row & 0x555, row & 0xaaa
    wrow = (hi >> 1) ^ (lo << 1) ^ hi
    return wrow if a == 2 else row ^ wrow


def umatprod(a, b):
    c = []
    for row in a:
        z = 0
        while row:
            j = ((row & -row).bit_length()-1) // 2
            z ^= times((row >> (2*j)) & 3, b[j])
            row &= ~(3 << (2*j))
        c.append(z)
    return tuple(c)


def unitary():
    one = tuple(1 << (2*i) for i in range(6))

    def elm(i, j, a):
        z = list(one)
        z[i] ^= times(a, one[j])
        if j < 3:
            z[j+3] ^= times(a ^ (a >> 1), one[i+3])
        elif j != i+3:
            z[j-3] ^= times(a ^ (a >> 1), one[i+3])
        return tuple(z)

    gen = [elm(i, j, a) for i in range(3) for j in range(i+1, 6)
           if j < 3 or j >= i+3 for a in ((1,) if i+3 == j else (1, 2))]
    # Each of these elementary factors has order two and is unitary.
    gram = one[3:] + one[:3]
    def dagger(a):
        return tuple(sum(((v ^ (v >> 1)) << (2*i))
                         for i, row in enumerate(a) for v in [(row >> (2*j)) & 3])
                     for j in range(6))
    def valid(g):
        require(umatprod(dagger(g), umatprod(gram, g)) == gram, "unitary form")
    for g in gen:
        valid(g)
        require(umatprod(g, g) == one, "unitary generators")
    bad = list(one)
    bad[0] ^= one[1]
    reject(lambda: valid(tuple(bad)), "unitary form")

    s = [one]
    for g in gen:
        s += [umatprod(h, g) for h in s]
    require(len(set(s)) == len(s) == 32768, "unitary Sylow")
    x = elm(0, 3, 1)
    sq = Counter()
    fibers = []
    for h in s:
        p = umatprod(h, h)
        sq[p] += 1
        if p == x:
            fibers.append(h)
    labels = ("22", "11 22", "12", "23", "11 23", "13 22")
    results = []
    for lab in labels:
        y = one
        for entry in lab.split():
            i, j = map(int, entry)
            y = umatprod(y, elm(i-1, j+2, 1))
        valid(y)
        def centralizes(g):
            return umatprod(g, y) == umatprod(y, g)
        # Conjugation on these shears depends just on the unitriangular
        # three-by-three diagonal block. Enumerate all distinct values.
        blocks = {}
        for h in s:
            blocks[tuple(row & 63 for row in h[:3])] = h
        require(len(blocks) == 64, "unitary diagonal blocks")
        size = 512*sum(centralizes(h) for h in blocks.values())
        entry = (size, sum(centralizes(h) for h in fibers),
                 sq[y], sq[umatprod(x, y)])
        results.append(entry)
        print("PSU6 binary", lab, entry)
    require([v[0] for v in results] == [8192,8192,16384,1024,1024,4096],
            "unitary Sylow centralizers")
    ok = [lab for lab, (n, a, b, c) in zip(labels, results)
          if (n, b, a, c) in results]
    require(ok == ["22", "11 23"], "unitary reversal")
    print("PSU6 reversible cases", ok, "and invalid unitary generator rejected")


if __name__ == "__main__":
    require(len(sys.argv) == 1, "no arguments")
    unitary()
    bincheck()
