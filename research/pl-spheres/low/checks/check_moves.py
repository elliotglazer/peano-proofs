"""Small trace stress tests for lo:small and the stated move convention."""
from collections import Counter
from itertools import combinations


def require(p):
    if not p:
        raise ValueError("invalid combinatorial move or sphere test")


def full(v):
    return {frozenset(t) for k in range(len(v)+1) for t in combinations(v, k)}


def faces(facets):
    return set().union(*(full(t) for t in facets))


def cycle(F):
    E = sorted(F)
    n = set().union(*E)
    require(len(E) == len(n) >= 3 and all(len(e) == 2 for e in E))
    least = min(n)
    ring = [least]
    now = least
    while True:
        edges = [e for e in E if now in e]
        require(len(edges) == 2)
        options = sorted(set().union(*edges) - set(ring))
        if not options:
            require(frozenset((ring[-1], least)) in E and len(ring) == len(n))
            return ring
        now = options[0]
        ring.append(now)


def legal(F, A, B, d):
    require(min(map(len, (A, B))) > 0 and not (A & B) and len(A|B) == d+2)
    require(all(len(t) == d+1 for t in F))
    K = faces(F)
    require(A in K and B not in K)
    require({f-A for f in K if A <= f} == full(B)-{B})
    R = frozenset({f for f in F if not A <= f} |
                  {(A-{a}) | B for a in A})
    require(faces(R) == {f for f in K if not A <= f} |
            {f | g for f in full(A)-{A} for g in full(B)})
    return R


def step(F, a, b):
    A, B = map(frozenset, (a, b))
    d = len(next(iter(F))) - 1
    R = legal(F, A, B, d)
    require(legal(R, B, A, d) == F)
    return R


def rings(F):
    K = faces(F)
    V, E = set().union(*F), {e for e in K if len(e) == 2}
    require(len(V)-len(E)+len(F) == 2)
    return {x: cycle({t-{x} for t in F if x in t}) for x in V}


def trace(F):
    n, made = len(set().union(*F)), 0
    for k in range(n, 4, -1):
        links = rings(F)
        require(len(links) == k)
        v = min(links, key=lambda x: (len(links[x]), x))
        ring = links[v]
        require(len(ring) <= 5)
        while len(ring) > 3:
            a, b, c, d = ring[:4]
            if {a, c} in faces(F):
                a, b, c = b, c, d
            F = step(F, (v, b), (a, c))
            made += 1
            ring = rings(F)[v]
        F = step(F, (v,), ring)
        made += 1
    V = set().union(*F)
    require(len(V) == 4 and F == full(V)-{frozenset(V)}-
            {t for t in full(V) if len(t)<3})
    require(made <= 3*(n-4))
    return made


def flip_closure(seeds):
    seen = set(seeds)
    queue = list(seen)
    while queue:
        F = queue.pop()
        for e in faces(F):
            if len(e) != 2:
                continue
            b = set().union(*(t-e for t in F if e <= t))
            if any(b <= t for t in F):
                continue
            other = frozenset({t for t in F if not e <= t} |
                              {frozenset({a}|b) for a in e})
            if other not in seen:
                queue.append(other)
                seen.add(other)
    return seen


def main():
    for n in range(3, 33):
        F = frozenset(frozenset((x, (x+1) % n)) for x in range(n))
        for i in range(n-3):
            ring = cycle(F)
            F = step(F, (ring[0],), (ring[-1], ring[1]))
        require(len(cycle(F)) == 3)
    print("cycles 3..32, target length 3 reached")
    tetra = frozenset(frozenset(t) for t in combinations(range(4), 3))
    for i, bad in enumerate((
            lambda: step(tetra, {0, 1}, {2, 3}),
            lambda: step(tetra, {0}, {1, 2, 3}),
            lambda: step(tetra, {0, 1}, {2, 7}),
            lambda: cycle({frozenset((x, x+1)) for x in range(4)}),
            lambda: rings({frozenset(((x%3, y%3), ((x+dx)%3, y%3),
                                      ((x+dx)%3, (y+dy)%3)))
                           for x in range(3) for y in range(3)
                           for dx, dy in ((1, 1), (-1, -1))}))):
        try:
            bad()
        except ValueError:
            continue
        raise ValueError(f"negative control {i} accepted")
    print("five malformed/forbidden controls rejected")
    cases = {tetra}
    for n in range(4, 8):
        if n > 4:
            seed = min(cases, key=lambda F: sorted(tuple(sorted(t)) for t in F))
            cases = flip_closure(step(seed, t, {n-1}) for t in seed)
        table = Counter(trace(f) for f in cases)
        print(f"n={n} labelled examples={len(cases)} trace frequencies",
              sorted(table.items()))


if __name__ == "__main__":
    main()
