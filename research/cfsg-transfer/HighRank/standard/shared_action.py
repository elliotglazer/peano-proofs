"""The sixteen lifts of a three-cycle in SharedField §2. Python 3."""
from collections import Counter
from itertools import product


def require(value, error):
    if not value:
        raise ValueError(error)


def linear(*cols):
    require(len(cols) == 4 and all(0 <= x < 16 for x in cols), 'columns')
    row = [0]
    for c in cols:
        row += [x ^ c for x in row]
    require(len(set(row)) == 16, 'singular matrix')
    return bytes(row)


identity = linear(1, 2, 4, 8)


def subgroup(generators):
    """Explore every positive word from the identity."""
    require(all(len(g) == 16 and g == linear(g[1], g[2], g[4], g[8])
                for g in generators), 'nonlinear map')
    queue = [identity]
    known = {identity}
    for x in queue:
        for g in generators:
            y = bytes(g[v] for v in x)
            if y not in known:
                known.add(y)
                queue.append(y)
                require(len(queue) <= 20160, 'group order')
    return known


def check():
    base = [linear(1, 2, 5, 10), linear(1, 2, 6, 11),
            linear(1, 3, 4, 12), linear(2, 3, 8, 12)]
    require(len(subgroup(base)) == 24, 'initial stabilizer')
    choices = Counter()
    for a, b, c in product(range(2), range(2), range(8)):
        y = linear(1, 4 ^ a, 6 ^ b, 8 ^ c)
        if len(subgroup([y])) != 3:
            continue
        order = len(subgroup(base + [y]))
        choices[order] += 1
        print(a, b, c, order)
    require(choices == {20160: 12, 2520: 4}, 'lift counts')
    bad = bytearray(identity)
    bad[3], bad[5] = bad[5], bad[3]
    for fail in (lambda: linear(1, 2, 3, 8),
                 lambda: subgroup([bytes(bad)])):
        try:
            fail()
        except ValueError:
            continue
        raise AssertionError('accepted invalid map')
    print('PASS', sorted(choices.items()), 'and two negative checks')


if __name__ == '__main__':
    check()
