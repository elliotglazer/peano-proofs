"""Exact three- to four-colour transition in the planar scalar ordering.

Only integer arithmetic and the Python standard library are used. Input
colours are checked on the whole graph after extension. The obstruction
is recomputed directly on its induced 106-vertex graph by branching.
"""
from array import array
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
from hn_prefix import coordinates, require, square, subtract

ROOT = Path(__file__).resolve().parents[1]/'research'


def all_edges(d, xs):
    """Group ordered scalar pairs, then generate each undirected edge once."""
    n = len(xs)
    groups = defaultdict(list)
    for i, x in enumerate(xs):
        groups[()].append(i*n+i)
        for j in range(i):
            h = square(subtract(x, xs[j]))
            groups[h].extend((i*n+j, j*n+i))
    unit = ((1, d*d),)
    edges = array('I')
    for h, left in groups.items():
        right = groups.get(subtract(unit, h))
        if right is None:
            continue
        for a, b in product(left, right):
            i, j = divmod(a, n)
            k, l = divmod(b, n)
            u, v = n*i+k, n*j+l
            require(u != v, 'loop')
            if u < v:
                edges.append(u)
                edges.append(v)
    return edges


def pack(n, edges):
    # There are fewer than 2^32 directed edges at each of these cutoffs.
    deg = array('I', [0])*n
    for v in edges:
        deg[v] += 1
    offset = array('I', [0])
    for h in deg:
        offset.append(offset[-1]+h)
    neighbours = array('I', [0])*len(edges)
    cursor = offset[:]
    for i in range(0, len(edges), 2):
        u, v = edges[i], edges[i+1]
        neighbours[cursor[u]] = v
        neighbours[cursor[v]] = u
        cursor[u] += 1
        cursor[v] += 1
    require(cursor[:-1] == offset[1:], 'adjacency')
    return deg, offset, neighbours


def test_colours(n, edges, palette, digits):
    deg, offset, neighbours = pack(n, edges)
    removed = array('I', (v for v, q in enumerate(deg) if q < palette))
    # Append at the first crossing. After deletion a vertex stays below k.
    t = 0
    while t < len(removed):
        u = removed[t]
        t += 1
        for j in range(offset[u], offset[u+1]):
            v = neighbours[j]
            deg[v] -= 1
            if deg[v] == palette-1:
                removed.append(v)
    live = [v for v in range(n) if deg[v] >= palette]
    require(len(live)+len(removed) == n, 'partition')
    require(len(digits) == len(live) and all('1' <= x <= str(palette) for x in digits),
            'length or palette')
    colours = bytearray(n)
    for u, c in zip(live, digits, strict=True):
        colours[u] = int(c)
    core_edges = sum(deg[v] for v in live)//2
    for u in reversed(removed):
        forbidden = 0
        for j in range(offset[u], offset[u+1]):
            forbidden |= 1 << colours[neighbours[j]]
        avail = ((2 << palette)-2) & ~forbidden
        require(avail, 'greedy extension')
        colours[u] = (avail & -avail).bit_length()-1
    counts = Counter(colours)
    require(all(1 <= c <= palette for c in counts), 'colour value')
    require(all(colours[edges[i]] != colours[edges[i+1]] for i in range(0, len(edges), 2)),
            'monochromatic edge')
    return len(live), core_edges, sorted(counts.items())


def obstruction(d, xs, vertices):
    require(all(type(p) is list and len(p) == 2 and
                all(type(x) is int and 0 <= x < len(xs) for x in p)
                for p in vertices), 'vertex')
    require(len(vertices) == len(set(map(tuple, vertices))), 'repetition')
    unit = ((1, d*d),)
    adj = [set() for _ in vertices]
    for i, (a, b) in enumerate(vertices):
        for j in range(i):
            c, e = vertices[j]
            if square(subtract(xs[a], xs[c])) == subtract(unit, square(subtract(xs[b], xs[e]))):
                adj[i].add(j)
                adj[j].add(i)
    return adj


def three(adj, omit=None):
    """X,Y,Z are vertices forbidden each colour by a coloured neighbour."""
    rows = [sum(1 << v for v in row) for row in adj]
    live = (1 << len(adj))-1
    if omit is not None:
        live ^= 1 << omit
    nodes = 0

    def search(U, X, Y, Z, used):
        nonlocal nodes
        nodes += 1
        if U == 0:
            return True
        if U & X & Y & Z:
            return False
        forced = U & ((X & Y) | (Y & Z) | (X & Z))
        if forced:
            vertex = forced & -forced
        else:
            candidates = (U & (X | Y | Z)) or U
            best = -1
            while candidates:
                i = candidates & -candidates
                candidates -= i
                size = (rows[i.bit_length()-1] & U).bit_count()
                if size > best:
                    best, vertex = size, i
        D = rows[vertex.bit_length()-1]
        U -= vertex
        if not (X & vertex) and search(U, X | D, Y, Z, max(used, 1)):
            return True
        if used >= 1 and not (Y & vertex) and search(U, X, Y | D, Z, max(used, 2)):
            return True
        return used >= 2 and not (Z & vertex) and search(U, X, Y, Z | D, 3)

    success = search(live, 0, 0, 0, 0)
    return success, nodes


def displayed_check(d, xs, vertices, adj):
    import re
    tex = (ROOT.parent/'releases'/'v1.22.0'/'prefix.tex').read_text('utf8')

    def grab(label):
        a = '% PX '+label+' table\n'
        b = '\n% PX end '+label+' table'
        require(tex.count(a) == tex.count(b) == 1, 'table labels')
        return tex.split(a)[1].split(b)[0]

    scalars = grab('scalar')
    positions = grab('vertex')
    triples = {}
    for line in scalars.splitlines():
        require(line.endswith('\\\\'), 'row')
        terms = line[:-2].split('&')
        require(len(terms) == 8, 'number of columns')
        for i in range(0, 8, 2):
            index = int(terms[i])
            m = re.fullmatch(r'\((-?\d+),(-?\d+),(-?\d+)\)', terms[i+1])
            require(m is not None and index not in triples, 'triple')
            a = tuple(map(int, m.groups()))
            require(xs[index] == tuple((j, t*(d//6)) for j, t in enumerate(a, 1) if t),
                    'sixths')
            triples[index] = a
    pairs = []
    for line in positions.splitlines():
        require(line.endswith('\\\\'), 'row')
        for z in line[:-2].split('&'):
            m = re.fullmatch(r'\((\d+),(\d+)\)', z)
            require(m is not None, 'pair')
            pairs.append(list(map(int, m.groups())))
    require(pairs == vertices and len(triples) == 40 and set(triples) ==
            {j for v in pairs for j in v}, 'table equality')
    coords = [list(zip(triples[i], triples[j])) for i, j in pairs]
    require(Counter(v[2] for v in coords) == Counter({(0, 0): 86, (-3, 0): 10,
                                                       (0, -3): 10}), 'layers')
    for i, p in enumerate(coords):
        for j, q in enumerate(coords[:i]):
            a, b, c = [(x-u, y-v) for (x, y), (u, v) in zip(p, q)]

            def dot(r, s):
                return r[0]*s[0]+r[1]*s[1]
            edge = (dot(a, b) == dot(a, c) == dot(b, c) == 0 and
                    dot(a, a)+2*dot(b, b)+3*dot(c, c) == 36)
            require(edge == (j in adj[i]), 'orthogonality')
            if edge:
                require((a[0]+a[1]+b[1]) % 4, 'two digits')
    print('tables', len(triples), len(pairs), 'all pairs', len(pairs)*(len(pairs)-1)//2)


def ten():
    from math import gcd, lcm
    from hn_prefix import words, verify
    data = [(q, v) for c in range(1, 18) for q in range(1, c+1)
            for v in words(c-q) if gcd(q, *(t for a, t in v)) == 1]
    d = lcm(*(q for q, v in data))
    xs = [tuple((a, t*(d//q)) for a, t in v) for q, v in data]

    def ix(*terms):
        return xs.index(tuple((a, t*(d//6)) for a, t in terms))

    P = [[ix((1, -6)), ix()], [ix(), ix((2, 6))], [ix((1, 6)), ix()],
         [ix((1, -3)), ix((3, 3))]]
    P += [[ix((1, 3*h), (6, h*k)), ix((2, 3), (3, k))]
          for h in (-1, 1) for k in (-1, 1)]
    P += [[ix(), ix()], [ix((1, 3)), ix((3, 3))]]
    adj = obstruction(d, xs, P)
    edges = [(i, j) for i, row in enumerate(adj) for j in row if i < j]
    require(len(edges) == 17 and max(map(max, P)) == 12790, 'ten vertices')
    require(not three(adj)[0], 'three diamonds')
    verify(edges, list(map(int, '1133232421')), 4)
    print('ten vertices', len(edges), 'largest index', max(map(max, P)))


def controls():
    d, xs = coordinates(3)
    K4 = [set(range(4))-{i} for i in range(4)]
    edges = [u for i in range(4) for j in range(i) for u in (j, i)]
    require(not three(K4)[0] and three(K4, 2)[0], 'clique test')
    test_colours(4, edges, 4, '')
    trials = [
        (lambda: obstruction(d, xs, [[0, 0], [0, 0]]), 'repetition'),
        (lambda: obstruction(d, xs, [[0, -1]]), 'vertex'),
        (lambda: obstruction(d, xs, [[0, True]]), 'vertex'),
        (lambda: obstruction(d, xs, [[0, 3]]), 'vertex'),
        (lambda: test_colours(4, edges, 3, '1231'), 'monochromatic edge'),
        (lambda: test_colours(4, edges, 3, '1234'), 'length or palette'),
        (lambda: test_colours(4, edges, 3, '123'), 'length or palette'),
    ]
    for trial, expected in trials:
        try:
            trial()
        except ValueError as exc:
            require(str(exc) == expected, 'wrong rejection')
        else:
            raise ValueError('invalid specimen')
    print('rejected', len(trials), 'clique and deletion passed')


def main():
    controls()
    ten()
    d, xs = coordinates(1247)
    require(d == 2520 and xs[-1] == ((1, 840), (2, 420)), 'transition scalar')
    vertices = json.loads((ROOT/'hn-prefix-1247.json').read_text('ascii'))
    graph = obstruction(d, xs, vertices)
    displayed_check(d, xs, vertices, graph)
    require(len(graph) == 106 and sum(map(len, graph)) == 512, 'size')
    require(three(graph) == (False, 2056), 'branching')
    trials = [three(graph, i) for i in range(106)]
    require(all(ok for ok, _ in trials), 'deletion')
    print('obstruction', len(graph), 256, 'nodes', 2056, 'deletions', len(trials),
          'deletion nodes', sum(c for _, c in trials))
    for n, k, ne, nv0, ne0 in [(1246, 3, 2075638, 199580, 616544),
                                (1275, 4, 2141956, 119305, 425668)]:
        d, xs = coordinates(n)
        edges = all_edges(d, xs)
        require(len(edges) == 2*ne, 'edge count')
        digits = ''.join((ROOT/f'hn-prefix-{n}.txt').read_text('ascii').split())
        nv, e, counts = test_colours(n*n, edges, k, digits)
        require((nv, e) == (nv0, ne0), 'core count')
        print('prefix', n, 'vertices', n*n, 'edges', ne,
              'core', nv, e, 'colour counts', counts)


if __name__ == '__main__':
    main()
