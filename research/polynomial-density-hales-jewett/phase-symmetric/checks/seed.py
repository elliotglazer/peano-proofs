"""PS-T02. Exhaustive majority and free-block tests, plus greedy load control."""
from collections import Counter
from itertools import combinations_with_replacement as multisets
from itertools import product


def check(value, detail):
    if not value:
        raise ValueError(detail)


def weight(x):
    return bin(x).count("1")


def contained(mask):
    x = mask
    while x:
        yield x
        x = (x-1) & mask
    yield 0


def batches(k, length, width):
    b = k * length
    n = b + (1 << k) * width
    all_bits = (1 << n) - 1
    vote = [(1 << length) - 1 << (i*length) for i in range(k)]
    data = [(1 << width) - 1 << (b+i*width) for i in range(1 << k)]
    selectors, seeds = [], []
    for x in range(1 << n):
        i = sum(1 << j for j, row in enumerate(vote) if 2*weight(row & x) > length)
        selectors.append(i)
        seeds.append((x & data[i]) >> (b+i*width))
    check(all(v == 1 << (n-width) for v in Counter(seeds).values()), "seed mass")
    subcubes = paths = tests = biased = 0
    for change in range(1 << n):
        h = weight(change & ((1 << b)-1))
        if h >= length:
            continue
        g = sum(bool(change & m) for m in data)
        tests += 1
        free = all_bits ^ change
        num = 1 << weight(free)
        unstable = touched = 0
        selector_counts = Counter()
        end_counts = Counter()
        fibers = {}
        for x in contained(free):
            paths += 1
            end_counts[seeds[x]] += 1
            i = selectors[x]
            if selectors[x | change] != i:
                unstable += 1
            elif data[i] & change:
                selector_counts[i] += 1
                touched += 1
            else:
                selector_counts[i] += 1
                q = (i, x & ~data[i])
                fibers.setdefault(q, []).append(seeds[x])
                for setting in contained(change):
                    check(seeds[x | setting] == seeds[x], "all fillings")
        subcubes += len(fibers)
        check(all(2**k * v <= num for v in selector_counts.values()), "selector mass")
        check(unstable**2 * (length-h+1) <= 2*h*h*num*num, "majority bound")
        check(touched * 2**k <= g*num, "touch bound")
        check(all(sorted(v) == list(range(1 << width)) for v in fibers.values()), "fiber")
        check(unstable + touched + (len(fibers) << width) == num, "partition")
        if any((v << width) > num for v in end_counts.values()):
            biased += 1
    check(biased, "endpoint bias not exercised")
    # Substituting parity in the first batch fails the vote estimate
    # when just its first bit is changed, for every completion.
    altered = sum((weight(x & vote[0]) ^ weight((x | 1) & vote[0])) & 1
                  for x in range(0, 1 << n, 2))
    check(altered == (1 << (n-1)) and length > 2, "parity control")
    print("k=%d L=%d T=%d, change sets=%d, exteriors=%d, fibers=%d, biased sets=%d"
          % (k, length, width, tests, paths, subcubes, biased))


def classes(d, n, count, ordered):
    cells = product(range(n), repeat=d) if ordered else multisets(range(n), d)
    bits = [[] for _ in range(n)]
    for q in cells:
        if min(q) != max(q):
            bits[min(q)].append(sum(1 << i for i in set(q)))
    groups = [[] for _ in range(count)]
    for row in bits:
        min(groups, key=len).extend(row)
    spread = max(map(len, groups)) - min(map(len, groups))
    check(spread <= d*n**(d-1), "load spread")
    over = 0
    for b in range(1 << n):
        touched = [sum((m & b) == m for m in xs) for xs in groups]
        check(sum(f > 0 for f in touched) <= weight(b), "block loss")
        over += int(sum(touched) > weight(b))
    check(over > 0, "single-bit bound control")
    return spread, over


if __name__ == "__main__":
    batches(1, 3, 2)
    batches(2, 3, 1)
    batches(1, 5, 2)
    for degree in (2, 3, 4):
        for order in (0, 1):
            spread, over = classes(degree, 8, 4, order)
            print("d=%d ordered=%d spread=%d bit overloads=%d" % (degree, order, spread, over))
