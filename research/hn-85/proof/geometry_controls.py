"""Exact point tests for the extra geometric filters."""
from fractions import Fraction as F
from csv import DictReader
from itertools import combinations, permutations, product
from pathlib import Path
import sys

if len(sys.argv) == 2:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from geometry85 import Support, S, WIDTH, tests_at
from verify import candidate_list, label


def require(ok):
    if not ok:
        raise ArithmeticError("geometric control failed")


w = F(*WIDTH)
O = (0, 0, 0)


def coords(x, y):
    # y is the vertical coordinate multiplied by sqrt(3).
    return tuple(a/w for a in (2*x, -x-y, y-x))


def enclosure(x, y):
    args = x+y+tuple(a-b for a, b in zip(x, y))
    return [v*S//1 for v in args], [-((-v*S)//1) for v in args]


def contains(l, h, x, y):
    return all(a <= v*S <= b for a, b, v in zip(l, h, x+y))


def midpoints():
    g = Support((2, 1))
    count = misses = 0
    for s0 in range(1, 25):
        # tan(theta/2) = sqrt(3) s0/512 gives rational c and L.
        t = F(s0, 512)
        c = (1-3*t*t)/(1+3*t*t)
        L = 6*t/(1+3*t*t)
        h = c-w
        if h < 0:
            continue
        for i in range(-2, 3):
            delta = h*i/4
            for Y in [F(j, 24) for j in range(-8, 9)]+[(c-L)/2, -(c-L)/2]:
                inside = 2*abs(Y-delta) <= c-L and 2*abs(Y+delta) <= c+L
                p = coords(w+delta-c/2, Y-L/2)
                q = coords(w+delta+c/2, Y+L/2)
                direct = (max(map(abs, p)) <= 1 and
                          max(abs(a-b) for a,b in zip(q,(4,-2,-2))) <= 1)
                require(inside == direct)
                if not direct:
                    continue
                ok = (2*S*h >= 24*w and L > 2*(1-w)+3*h
                      and all(3*(w-L/2+z*delta)**2
                              +(w/2+abs(Y+z*3*h/2))**2 < 3 for z in (-1, 1)))
                if ok:
                    # Test all six vertices of the cell at each completion.
                    for sign in (-1, 1):
                        X = w/2+sign*delta-L/2
                        Z = Y+sign*3*h/2
                        require(max(2*abs(X), abs(X)+abs(Z)) < 3*w-2)
                        for x, y in ((w/2, w/2), (-w/2, w/2), (0, w)):
                            for v in (-y, y):
                                require((X-x)**2+(Z-v)**2/3 < 1)
                for perm in permutations(range(3)):
                    for sign in (-1, 1):
                        def move(u):
                            return tuple(sign*u[a] for a in perm)
                        g.prepare(((0, 1),), set(), (O, move((4, -2, -2))))
                        g.skip = 0
                        x, y = move(p), move(q)
                        l, u = enclosure(x, y)
                        if ok:
                            require(g.apex(l, u))
                            count += 1
                        elif not g.apex(l, u):
                            misses += 1
    require(count > 0 and misses > 0)
    print("qualifying tests retained", count, "other tests rejected", misses)


def required_colours():
    g = Support((2, 1))
    n = 0
    for perm in permutations(range(3)):
        for sign in (-1, 1):
            def move(u):
                return tuple(sign*u[a] for a in perm)
            x = coords(F(0), F(0))
            y = move(coords(F(1), F(0)))
            centres = (O, move((2, -1, -1)))
            g.cells = tests_at(centres, (0, 1, 2, 3))
            colours = [label(move(q)) for q in ((1, -2, 1), (1, 1, -2))]
            require(len(set(colours)) == 2)
            g.rows = [((0, 1, -1, d),) for d in colours]
            l, h = enclosure(x, y)
            require(g.coherent(l, h) is not None and contains(l, h, x, y))
            g.rows.append(((0, 1, -1, label(O)),))
            require(g.coherent(l, h) is None)
            n += 1
    print("two admissible colours retained and third rejected", n)


def marking_control():
    """Recompute the marking orbits without calling representatives()."""
    rows = set()
    totals = [[0, 0, 0, 0] for i in range(5)]
    with Path(__file__).with_name("cases.tsv").open(encoding="utf8", newline="") as f:
        for row in DictReader(f, delimiter="\t"):
            pairs = row['marked_pairs']
            marks = () if pairs == '-' else tuple(tuple(map(int, z.split('-')))
                                                  for z in pairs.split(','))
            item = (int(row['candidate']), marks)
            require(item not in rows and len(marks) == int(row['B']))
            rows.add(item)
            t = totals[len(marks)]
            t[0] += 1
            t[1] += int(row['assignments'])
            t[2] += int(row['boxes'])
            t[3] = max(t[3], int(row['depth']))
    expected = set()
    for index, (shape, a, c, forced, _) in enumerate(candidate_list(1)):
        paths = []
        for length in shape:
            start = sum(map(len, paths))
            paths.append(tuple(range(start, start+length)))
        bad = [(v, v+1) for path in paths for v in path[:-1]]
        require(forced == {(i, j) for i, j in bad if a[i] & a[j]})
        images = []
        for pi in permutations(paths):
            if tuple(map(len, pi)) != shape:
                continue
            for s in product((1, -1), repeat=len(pi)):
                p = sum((path[::sign] for path, sign in zip(pi, s)), ())
                if all((c[i] == c[j]) == (c[p[i]] == c[p[j]])
                       and ((a[i] >> j) & 1) == ((a[p[i]] >> p[j]) & 1)
                       for i, j in combinations(range(len(c)), 2)):
                    images.append(tuple(tuple(sorted((p[i], p[j]))) for i, j in bad))
        for mask in range(16):
            chosen = [j for j in range(4) if mask & 2**j]
            if forced.issubset({bad[j] for j in chosen}):
                expected.add((index, min(tuple(sorted(image[j] for j in chosen))
                                         for image in images)))
    require(rows == expected)
    require(totals == [[4, 516, 1332, 12], [46, 2528, 130466, 38],
                       [110, 20916, 97534, 23], [105, 75178, 142756, 35],
                       [42, 129434, 24940, 2]])
    print("marking orbits and recorded totals", len(rows))


if __name__ == "__main__":
    require(S == 4096 and w == F(143, 145))
    midpoints()
    required_colours()
    marking_control()
