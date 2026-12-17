"""Independent small-surface checks for the rank and chord arguments.
No input, no network, and no inference to arbitrary vertex sets.
"""
from collections import Counter
from itertools import combinations
from math import factorial


def require(test, why):
    if not test:
        raise ValueError(why)


def bits(n):
    while n:
        m = n & -n
        n ^= m
        yield m


def bitset(xs):
    return sum(1 << x for x in xs)


def small_graph(n):
    """All degree-two graphs on {0,...,n-1} by completing adjacency rows."""
    edges = []
    deg = [0]*n

    def rec(i):
        if i == n:
            yield tuple(edges)
            return
        for nn in combinations([j for j in range(i+1, n) if deg[j] < 2], 2-deg[i]):
            for j in nn:
                deg[j] += 1
                edges.append((1 << i) | (1 << j))
            yield from rec(i+1)
            for j in nn:
                deg[j] -= 1
                edges.pop()
    yield from rec(0)


def connected(universe, facets):
    hit = universe & -universe
    while True:
        prior = hit
        for f in facets:
            if hit & f:
                hit |= f
        if prior == hit:
            return hit == universe


def cycle(n):
    yes = no = steps = 0
    for graph in small_graph(n):
        full = (1 << n) - 1
        if not connected(full, graph):
            no += 1
            continue
        yes += 1
        graph = set(graph)
        while len(graph) > 3:
            v = full & -full
            sides = {e for e in graph if v & e}
            require(len(sides) == 2, "wrong degree in graph")
            i, j = sides
            new = i ^ j
            require(new not in graph, "illegal cycle removal")
            graph.difference_update(sides)
            graph.add(new)
            full ^= v
            steps += 1
        require(graph == {full ^ v for v in bits(full)}, "not a triangle boundary")
    require(yes == factorial(n-1)//2 and steps == (n-3)*yes, "wrong cycle totals")
    return yes, no, steps


def init(n):
    vertices = [1 << j for j in range(n)]
    edges = [a+b for a, b in combinations(vertices, 2)]
    triangles = [a+b+c for a, b, c in combinations(vertices, 3)]
    index = {t:1 << i for i,t in enumerate(triangles)}
    incidence = {e:sum(index[e|v] for v in vertices if not v & e) for e in edges}
    # Every two-cycle contains a forced set of faces on the first vertex.
    # Each generator contains one off-vertex triangle and the cone on its rim.
    basis = [sum(index[(t|1) ^ v] for v in bits(t|1)) for t in triangles if not t & 1]
    return vertices, edges, triangles, index, incidence, basis


def catalogue(n):
    vertices, edges, triangles, index, incidence, basis = init(n)
    by_label = {value:key for key,value in index.items()}
    def admissible(chain):
        # The parity check is furnished by the basis. Exclude edges of degree >=4.
        for mask in incidence.values():
            x = chain & mask
            if x:
                y = x & (x-1)
                if not y or y & (y-1):
                    return False
        return True

    def cycles():
        chain = 0
        for r in range(1, 1 << len(basis)):
            # Reflected Gray order toggles the least nonzero bit index of r.
            chain ^= basis[(r & -r).bit_length()-1]
            if admissible(chain):
                yield tuple(by_label[j] for j in bits(chain))

    count = Counter()
    surfaces = {}
    for tt in cycles():
        whole = (1 << n)-1
        if not connected(whole, tt):
            continue
        links = {}
        for v in vertices:
            rim = [f ^ v for f in tt if f & v]
            vv = 0
            for e in rim:
                vv |= e
            if not vv or not connected(vv, rim):
                break
            require(len(rim) >= 3, "link shorter than a triangle")
            walk = [vv & -vv]
            for a in walk:
                nxt = [e ^ a for e in rim if e & a and (e ^ a) not in walk]
                if nxt:
                    walk.append(nxt[0])
            require(len(walk)==len(rim) and (walk[-1]|walk[0]) in rim, "bad link cycle")
            links[v] = tuple(walk)
        else:
            chi = n - len(tt)//2
            count[chi] += 1
            surfaces[frozenset(tt)] = (chi,links)
    return vertices, count, surfaces, 1 << len(basis)


def check_steps(n, vertices, surfaces, smaller):
    """Check every local removal and every permitted flip at the vertices used."""
    stats = Counter()
    for tri, (chi, links) in surfaces.items():
        if chi != 2:
            # Hypothesis test. Does the chord obstruction actually fail here?
            for v, rim in links.items():
                for a,b,c,d in combinations(rim,4):
                    if a in links[c] and b in links[d]:
                        stats["bad chi with crossing"] += 1
                        break
                else:
                    continue
                break
            continue
        if n == 4:
            require(tri == frozenset(15 ^ v for v in vertices), "wrong terminal state")
            continue
        low = 0
        for v, rim in links.items():
            for a,b,c,d in combinations(rim,4):
                require(a not in links[c] or b not in links[d], "crossing chords")
            if len(rim) > 5:
                continue
            low += 1
            # Chord-free neighbor supplied by the fan construction.
            choices = [w for w in rim if len(set(links[w]) & set(rim))==2]
            require(choices, "no suitable fan contraction")
            for w in choices:
                projected = {(f ^ v) | w if f & v else f for f in tri if f & (v|w) != (v|w)}
                require(len(projected) == len(tri)-2, "fan collision")
                # Normalize by exchanging the deleted name with the last one.
                last = vertices[-1]
                candidate = frozenset((f ^ last) | v if f & last else f for f in projected)
                require(candidate in smaller and smaller[candidate][0] == 2, "failed fan contraction")
                stats["fan"] += 1
            if len(rim) == 3:
                new = sum(rim)
                require(new not in tri, "forbidden closing triangle")
                out = {f for f in tri if not f & v}
                out.add(new)
                last = vertices[-1]
                candidate = frozenset((f ^ last) | v if f & last else f for f in out)
                require(candidate in smaller and smaller[candidate][0]==2, "failed vertex deletion")
                stats["delete"] += 1
            else:
                flips = 0
                for i,b in enumerate(rim):
                    a,c = rim[i-1],rim[(i+1)%len(rim)]
                    if c in links[a]:
                        continue
                    old = {f for f in tri if f & (b|v)==(b|v)}
                    require(old=={v|b|a,v|b|c}, "wrong star of diagonal")
                    new = (tri - old) | {v|a|c,b|a|c}
                    require(new in surfaces, "flip leaves surface list")
                    post, revised = surfaces[new]
                    require(post==2 and len(revised[v])==len(rim)-1, "flip does not decrease")
                    stats["flip"] += 1
                    flips += 1
                require(flips, "no first diagonal")
        require(low, "no vertex of degree <= 5")
    return stats


def main():
    print("LT-D1 n connected disconnected steps")
    for n in range(3,10):
        print(n,*cycle(n))
    print("LT-D2 n binary-cycles Euler-totals fan-contractions deletions flips excluded-crossing")
    prior = {}
    for n in range(4,8):
        vertices,count,surfaces,cycles = catalogue(n)
        stats = check_steps(n,vertices,surfaces,prior)
        print(n,cycles,dict(sorted(count.items())),stats["fan"],stats["delete"],
              stats["flip"],stats["bad chi with crossing"])
        if n >= 6:
            require(stats["bad chi with crossing"]>0, "negative control was not active")
        prior = {k:v for k,v in surfaces.items() if v[0]==2}


if __name__ == "__main__":
    main()
