"""TG-EC45. Threshold ranks in the masking graph, using ordinary field elimination."""
from fractions import Fraction as Q
from itertools import product


def require(cond, message):
    if not cond:
        raise ValueError(message)


def rank(edges, p):
    # Incidence rows with the common origin (vertex 0) deleted.
    rows = [[int(i == v) - int(i == w) for i in range(1, 6)] for v, w in edges]
    top = 0
    for i in range(5):
        for h in range(top, len(rows)):
            if rows[h][i]:
                break
        else:
            continue
        rows[top], rows[h] = rows[h], rows[top]
        if p:
            scale = pow(rows[top][i], -1, p)
            rows[top] = [(a*scale) % p for a in rows[top]]
        else:
            rows[top] = [Q(a, rows[top][i]) for a in rows[top]]
        for h in range(top+1, len(rows)):
            reduction = [a - rows[h][i]*b for a, b in zip(rows[h], rows[top])]
            rows[h] = [a % p for a in reduction] if p else reduction
        top += 1
    return top


def main():
    # Each list has two private vertices. Edge classes may be parallel.
    old = ((0, 2), (0, 2), (2, 1), (0, 3), (3, 1), (0, 1))
    new = ((0, 4), (4, 5), (4, 5), (5, 1))
    dummy = tuple((u, 0 if v == 1 else v) for u, v in new)
    singleton = ((0, 1),)
    count = 0
    altered = [False, False, False]
    hits = [0, 0]
    for p, size in product((0, 2, 3), (1, 4)):
        added = singleton if size == 1 else new
        collapsed = ((0, 0),) if size == 1 else dummy
        for choices in product((0, 1), repeat=len(old)+size):
            o, n = choices[:len(old)], choices[len(old):]
            first = tuple(e for e, on in zip(old, o) if on)
            second = tuple(e for e, on in zip(added, n) if on)
            third = tuple(e for e, on in zip(collapsed, n) if on)
            value = rank(first+second, p)-rank(first, p)-rank(third, p)
            connected = ((o[0] or o[1]) and o[2]) or (o[3] and o[4]) or o[5]
            complete = n[0] if size == 1 else n[0] and (n[1] or n[2]) and n[3]
            require(value == int(complete and not connected), "threshold rank")
            hits[value] += 1
            altered[0] |= value != int(complete)
            altered[1] |= value != int(any(n) and not connected)
            altered[2] |= value != int(all(n) and not connected)
            count += 1
    require(all(altered), "missed an altered criterion")
    print("TG-EC45 threshold subsets over Q, F2, F3", count)
    print("TG-EC45 zero and one rank increments", *hits)
    print("TG-EC45 rejected changes ignore-old-path partial-path require-all-parallels")


if __name__ == "__main__":
    main()

