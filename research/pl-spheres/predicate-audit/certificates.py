"""PL-PD1. Finite witness translations on standard test complexes.
Python 3.9+, standard library. No search for an exotic example.
"""
from fractions import Fraction
from itertools import combinations

F = frozenset


def need(flag, msg):
    if not flag:
        raise ValueError(msg)


def reject(reason, operation):
    try:
        operation()
    except ValueError as exc:
        need(str(exc) == reason, "unexpected rejection: " + str(exc))
        print("  rejected", reason)
        return
    raise RuntimeError("invalid input accepted: " + reason)


def bits(n):
    word = bin(n + 1)[2:]
    return "0" * (len(word) - 1) + word


def write(obj, bracket):
    """Two numerical encodings, each with one initial high bit."""
    def emit(t):
        if type(t) is int:
            return "0" + bits(2 * t if t >= 0 else -2 * t - 1)
        need(type(t) is tuple, "tuple")
        body = "".join(emit(x) for x in t)
        if bracket:
            return "10" + body + "11"
        return "1" + bits(len(t)) + body
    return int("1" + emit(obj), 2)


def read(n, bracket):
    need(n > 0, "bad code")
    w, i = bin(n)[3:], 0

    def take():
        nonlocal i
        need(i < len(w), "truncated code")
        i += 1
        return int(w[i - 1])

    def number():
        k = 0
        while not take():
            k += 1
        b = 1
        for _ in range(k):
            b = 2 * b + take()
        return b - 1

    def item():
        if not take():
            z = number()
            return z // 2 if z % 2 == 0 else -1 - z // 2
        if not bracket:
            return tuple(item() for _ in range(number()))
        need(not take(), "unexpected end")
        out = []
        while w[i:i + 2] != "11":
            out.append(item())
        take()
        take()
        return tuple(out)

    out = item()
    need(i == len(w), "trailing data")
    return out


def simplex(vertices):
    return {F(c) for a in range(len(vertices) + 1)
            for c in combinations(vertices, a)}


def rim(vertices):
    return simplex(vertices) - {F(vertices)}


def link(k, a):
    return {f - a for f in k if a <= f}


def vertices(k):
    return tuple(sorted(F().union(*k)))


def complex_code(d, k):
    return vertices(k), tuple(sorted(tuple(sorted(f)) for f in k
                                     if len(f) == d + 1))


def pure(d, code):
    v, tops = code
    need(type(d) is int and d >= 0 and tops, "dimension")
    need(all(type(x) is int and x >= 0 for x in v), "vertex")
    need(len(v) == len(set(v)), "vertex repetition")
    need(all(len(t) == d + 1 and len(set(t)) == d + 1 for t in tops), "size")
    need(set(v) == set().union(*tops), "unused vertex")
    need(len({F(t) for t in tops}) == len(tops), "duplicate facet")
    return set().union(*(simplex(f) for f in tops))


def move(d, k, a, b):
    need(a and b and not a & b and len(a) + len(b) == d + 2, "exchange")
    need(a in k, "missing center")
    need(b not in k, "occupied replacement")
    need(link(k, a) == rim(b), "inexact link")
    out = {f for f in k if not a <= f} | {x | y for x in rim(a)
                                           for y in simplex(b)}
    need(pure(d, complex_code(d, out)) == out, "not pure")
    return out


def step(d, k, arrow):
    tag, s, t = arrow
    need(all(type(x) is int and x >= 0 for x in s + t), "letter")
    if tag == 0:
        need(len(set(s)) == len(s) and len(set(t)) == len(t), "duplicates")
        return move(d, k, F(s), F(t))
    need(tag == 1 and tuple(sorted(s)) == vertices(k)
         and len(t) == len(s) == len(set(t)), "bad relabeling")
    rename = dict(zip(s, t))
    return {F(rename[x] for x in f) for f in k}


def replay(d, k, arrows):
    states = [complex_code(d, k)]
    for arrow in arrows:
        old = k
        k = step(d, k, arrow)
        tag, s, t = arrow
        need(step(d, k, (tag, t, s)) == old, "inverse move")
        states.append(complex_code(d, k))
    need(k == rim(range(d + 2)), "wrong target")
    return tuple(states)


def expand(d, k, arrows):
    return arrows, replay(d, k, arrows)


def compress(d, k, trace):
    arrows, given = trace
    actual = replay(d, k, arrows)
    need(len(actual) == len(given) and
         all(pure(d, x) == pure(d, y) for x, y in zip(actual, given)),
         "different intermediate complex")
    return arrows


def detsign(values):
    return (-1)**sum(a > b for a, b in combinations(values, 2))


def face_lists(k, d):
    return tuple(tuple(sorted(tuple(sorted(s)) for s in k if len(s) == j + 1))
                 for j in range(d + 1))


def identity(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def times(a, b):
    need(len(a[0]) == len(b), "matrix type")
    nz = [tuple((j, x) for j, x in enumerate(r) if x) for r in a]
    return tuple(tuple(sum(x * b[j][k] for j, x in row)
                       for k in range(len(b[0]))) for row in nz)


def cone_bases(k, d):
    """Boundary simplex, smallest vertex as apex, sorted face convention."""
    apex = min(vertices(k))
    for names in face_lists(k, d):
        columns = []
        for s in names:
            if s[0] == apex:
                columns.append({s: 1})
            else:
                cone = (apex,) + s
                columns.append({cone[:i] + cone[i+1:]: (-1)**i
                                for i in range(len(cone))})
        mat = tuple(tuple(a.get(v, 0) for a in columns) for v in names)
        inv = tuple(tuple(2 * (i == j) - x for j, x in enumerate(row))
                    for i, row in enumerate(mat))
        yield mat, inv


def check_bases(k, d, pairs):
    names = face_lists(k, d)
    need(len(pairs) == d + 1, "matrix count")
    used = set()
    for r, (u, inv) in enumerate(pairs):
        n = len(names[r])
        for m in (u, inv):
            need(len(m) == n and all(len(row) == n for row in m), "square")
            need(all(type(x) is int for row in m for x in row), "integrality")
        need(times(inv, u) == identity(n) == times(u, inv), "inverse")
        if r == 0:
            continue
        bd = tuple(tuple((-1)**s.index(next(iter(set(s) - set(t))))
                         if set(t) < set(s) else 0 for s in names[r])
                   for t in names[r - 1])
        new = times(pairs[r - 1][1], times(bd, u))
        for j, col in enumerate(zip(*new)):
            nonzero = [(i, x) for i, x in enumerate(col) if x]
            if not nonzero:
                continue
            need(len(nonzero) == 1 and nonzero[0][1] == 1, "pair coefficient")
            slots = {(r, j), (r - 1, nonzero[0][0])}
            need(used.isdisjoint(slots), "overlap")
            used.update(slots)
    unpaired = [r for r in range(d + 1) for j in range(len(names[r]))
                if (r, j) not in used]
    need(unpaired == [0, d], "unpaired degrees")


def relabel_bases(d, k, pairs, p, signs=True):
    names = face_lists(k, d)
    for r, (u, inv) in enumerate(pairs):
        old = names[r]
        images = [tuple(p[v] for v in f) for f in old]
        new = sorted(tuple(sorted(f)) for f in images)
        signed = tuple(tuple((detsign(f) if signs else 1)
                             if t == tuple(sorted(f)) else 0
                             for f in images) for t in new)
        yield times(signed, u), times(inv, tuple(zip(*signed)))


def edge_ok(k, a, b):
    return F((a, b)) in k


def elementary(k, short, long):
    """One insertion or triangle expansion, preserving endpoints."""
    for j, x in enumerate(short):
        if long[:j + 1] != short[:j + 1] or not long[j + 1:]:
            continue
        y = long[j + 1]
        if len(long) == len(short) + 2:
            if x != y and long[j + 2:] == short[j:] and edge_ok(k, x, y):
                return True
        if len(long) == len(short) + 1 and long[j + 2:] == short[j + 1:]:
            if y == x:
                return True
            if j + 1 < len(short):
                tri = F((x, y, short[j + 1]))
                if len(tri) == 3 and tri in k:
                    return True
    return False


def check_paths(k, data):
    """Here the tree is supplied in parent-before-child order."""
    root, edges, words = data
    path = {root: (root,)}
    for x, y in edges:
        need(x in path and y not in path and edge_ok(k, x, y), "tree")
        path[y] = path[x] + (y,)
    need(set(path) == set(vertices(k)), "spanning")
    left = {e for e in k if len(e) == 2} - set(map(F, edges))
    for seq in words:
        first = seq[0]
        choices = [e for e in left
                   if any(first == path[x] + path[y][::-1]
                          for x, y in (tuple(e), tuple(e)[::-1]))]
        need(len(choices) == 1 and seq[-1] == (root,), "based endpoints")
        left.remove(choices[0])
        for s in seq:
            need(all(edge_ok(k, a, b) for a, b in zip(s, s[1:])), "invalid path")
        for s, t in zip(seq, seq[1:]):
            need(elementary(k, s, t) or elementary(k, t, s), "illegal reduction")
    need(not left, "missing nontree loop")


def star_data(v):
    r = v[0]
    return (r, tuple((r, y) for y in v[1:]),
            tuple(((r, y, x, r), (r, x, r), (r,), (r, r), (r, y, r, r),
                   (r, r), (r,)) for x, y in combinations(v[1:], 2)))


def examples(d, v):
    if not d:
        return ()
    k = rim(v)
    return (tuple(((1, vertices(link(k, F((u,)))), tuple(range(d + 1))),)
                  for u in v), star_data(v) if d >= 2 else (),
            tuple(cone_bases(k, d)))


def convert(d, code, data, to_full):
    k = pure(d, code)
    v = vertices(k)
    if not d:
        need(len(v) == 2 and data == (), "zero convention")
        return ()
    traces, rooted, bases = data
    need(len(v) == len(traces), "link count")
    convert_trace = expand if to_full else compress
    copied = tuple(convert_trace(d - 1, link(k, F((u,))), t)
                   for u, t in zip(v, traces))
    if d >= 2:
        check_paths(k, rooted)
    else:
        need(rooted == (), "no simple connectivity in dimension one")
    check_bases(k, d, bases)
    return copied, rooted, bases

def main():
    print("d  old(C) bits  new(C) bits  proper nonempty link tests  round-trip")
    for d in range(7):
        v = tuple((7 + 19*i) * (i + 2) for i in range(d + 2))
        k = rim(v)
        case = complex_code(d, k)
        coarse = (case, examples(d, v))
        old = write(coarse, True)
        source, accepted = read(old, True)
        new = write((source, convert(d, source, accepted, True)), False)
        copy, full = read(new, False)
        need((copy, convert(d, copy, full, False)) == coarse, "certificate copy")
        total = 0
        for a in k - {F()}:
            l = k
            for x in sorted(a):
                l = link(l, F((x,)))
            need(l == link(k, a), "nested links")
            if len(a) == d + 1:
                need(l == {F()}, "facet link")
            else:
                w = vertices(l)
                replay(d - len(a), l, ((1, w, tuple(range(len(w)))),))
                total += 1
        p = dict(zip(v, v[::-1]))
        if d:
            check_bases(k, d, tuple(relabel_bases(d, k, accepted[2], p)))
        a = v[1:]
        z = (2**70 + d,)
        steps = ((0, a, z), (0, z, a), (1, v, tuple(reversed(range(d + 2)))))
        full_trace = expand(d, k, steps)
        kcode, back = read(write((case, full_trace), False), False)
        simple = compress(d, pure(d, kcode), back)
        source, short = read(write((case, simple), True), True)
        need(source == case and expand(d, pure(d, source), short) == full_trace,
             "trace copy")
        replay(d, rim(range(d + 2)), ())
        print(d, old.bit_length(), new.bit_length(), total, "OK")
    print("negative controls")
    reject("truncated code", lambda: read(old >> 1, True))
    reject("trailing data", lambda: read(new << 1, False))
    v = tuple(range(6))
    k = rim(v)
    case, w = complex_code(4, k), examples(4, v)
    vs, facets = case
    reject("duplicate facet", lambda: pure(4, (vs, facets + (facets[-1][::-1],))))
    reject("unused vertex", lambda: pure(4, (vs + (91,), facets)))
    reject("zero convention", lambda: convert(0, ((0,), ((0,),)), (), True))
    reject("occupied replacement",
           lambda: move(1, rim((1, 2, 3)), F((1,)), F((2, 3))))
    reject("inexact link",
           lambda: move(1, simplex((0, 1)) | simplex((0, 2)) | simplex((0, 3)),
                        F((0,)), F((1, 2))))
    split = move(4, k, F(v[1:]), F((9,)))
    reject("wrong target", lambda: replay(4, split, ()))
    reject("bad relabeling", lambda: step(4, k, (1, v, (0,)*6)))
    path = ((0, v[1:], (9,)), (0, (9,), v[1:]))
    reject("different intermediate complex", lambda: compress(4, k, (path, (case,)*3)))
    links, (r, edges, loops), bases = w
    reject("link count", lambda: convert(4, case, (links[:-1], w[1], bases), True))
    reject("missing nontree loop", lambda: check_paths(k, (r, edges, loops[:-1])))
    illegal = ((loops[0][0], (r,)),) + loops[1:]
    reject("illegal reduction", lambda: check_paths(k, (r, edges, illegal)))
    reject("illegal reduction",
           lambda: check_paths({s for s in k if len(s) <= 2}, (r, edges, loops)))
    reject("pair coefficient", lambda: check_bases(
        k, 4, tuple(relabel_bases(4, k, bases, dict(zip(v, v[::-1])), signs=False))))
    u, inv = bases[0]
    twice = tuple(tuple(2*x for x in row) for row in u)
    reject("inverse", lambda: check_bases(k, 4, ((twice, inv),) + bases[1:]))
    half = tuple(tuple(Fraction(x, 2) for x in row) for row in inv)
    reject("integrality", lambda: check_bases(k, 4, ((twice, half),) + bases[1:]))
    # Block-diagonal sum of two accepted cycles. Every link has two points.
    c = rim(range(3))
    two = c | rim(range(3, 6))
    need(all(len(vertices(link(two, F((j,))))) == 2 for j in v), "bad example")
    def dbl(matrix):
        zeros = (0,) * len(matrix)
        return tuple(row + zeros for row in matrix) + tuple(zeros + row for row in matrix)
    pairs = tuple((dbl(m), dbl(n)) for m, n in cone_bases(c, 1))
    reject("unpaired degrees", lambda: check_bases(two, 1, pairs))
    print("all controls passed")


if __name__ == "__main__":
    main()

