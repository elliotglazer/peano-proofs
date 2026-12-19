"""Independent tests for T04 and T03. Run python -B -X utf8 check_model.py."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from local_checks import check, Cubic, rejected


FIELD = Cubic(3)  # X^3 = X + 1
K = range(27)
add, mul = FIELD.add, FIELD.mul
plus, times, sub, power = FIELD.plus, FIELD.times, FIELD.sub, FIELD.power
opp = [mul[2, x] for x in K]
inv = [power(x, 25) for x in K]
sig = [power(x, 9) for x in K]
R = range(7)
eye = tuple(tuple(int(i == j) for j in R) for i in R)
pairs = [(0, 1), (0, 2), (1, 4), (1, 5), (2, 5), (4, 6), (5, 6)]
pivots = [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5), (0, 6), (1, 4),
          (1, 5), (1, 6), (2, 5), (2, 6), (3, 6), (4, 6), (5, 6)]
coefficient_file = Path(__file__).resolve().parents[2]/'B4/data/half-certificate.json'
digest = '95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0'


def dense(A):
    d = {(i, j): x for i, j, x in A}
    return tuple(tuple(d.get((i, j), 0) for j in R) for i in R)


def tr(A):
    return tuple(zip(*A))


def apply(A, v):
    return tuple(plus(*(mul[x, y] for x, y in zip(r, v) if x and y)) for r in A)


def matmul(A, B):
    rows = []
    for r in A:
        z = [0]*7
        for k, x in enumerate(r):
            if x:
                for j, y in enumerate(B[k]):
                    if y:
                        z[j] = add[z[j], mul[x, y]]
        rows.append(tuple(z))
    return tuple(rows)


def word(A, *factors):
    for B in factors:
        A = matmul(A, B)
    return A


def combine(terms):
    rows = [[0]*7 for _ in R]
    for x, A in terms:
        if x:
            for i, r in enumerate(A):
                for j, y in enumerate(r):
                    if y:
                        rows[i][j] = add[rows[i][j], mul[x, y]]
    return tuple(map(tuple, rows))


def evaluate(row):
    check((row['p'], row['n'], row['exponents']) == (3, 7, [3, 1]), 'G2 index')
    roots = {}
    for k, node, I, A, B in row['roots']:
        I, A, B = map(dense, (I, A, B))
        check(I == eye, 'value at zero')
        roots[k, node] = [combine([(1, I), (x, A), (mul[x, x], B)]) for x in K]
    return roots


def project(A, sign=2):
    v = [A[i][j] for i, j in pairs]
    v[3] = add[v[3], mul[sign, A[0][6]]]
    return tuple(v)


def weyl(roots, node, t):
    x = roots[1, node][t]
    return word(x, roots[-1, node][opp[inv[t]]], x)


def interpolate(row, roots, sign=2):
    W = [dense(A) for A, _ in row['basis']]
    for k, X in enumerate(W):
        check([X[i][j] for i, j in pivots] == [int(k == h) for h in range(14)], 'basis')
        check(project(X, sign) == tr(dense(row['basis'][k][1]))[0], 'coefficient graph')
    form = dense([(i, 6-i, x) for i, x in enumerate((1, 2, 1, 1, 1, 2, 1))])
    for (eps, node), charts in roots.items():
        for a, b in product(range(3), repeat=2):
            check(matmul(charts[a], charts[b]) == charts[add[a, b]], 'addition')
        for x in range(1, 8):
            g = charts[x]
            g1 = roots[eps, 1-node][power(x, (3, 1)[node])]
            check(word(tr(g), form, g) == form, 'isometry')
            for X in W:
                Y = word(g, X, tr(g))
                check(combine((Y[i][j], A) for (i, j), A in zip(pivots, W)) == Y, 'domain')
                check(project(Y) == apply(g1, project(X)), 'intertwiner')
    for i in range(2):
        for x in range(1, 8):
            diag = dense([(j, j, power(x, w[i] % 26)) for j, w in enumerate(row['weights'])])
            check(matmul(weyl(roots, i, x), weyl(roots, i, 2)) == diag, 'torus')
    print('interpolation at seven points in F27, graph images 392, torus values 14')


def split(roots):
    n, m = [weyl(roots, i, 1) for i in range(2)]
    w = word(n, m, n, m, n, m)
    check(w == word(m, n, m, n, m, n) == word(m, n, tr(m), n, m, tr(n)), 'exchanger')
    check(w == dense([(6-i, i, 1+i % 2) for i in R]), 'signs')
    t = word(n, n, m, m)

    def conj(d, charts):
        return [word(d, g, tr(d)) for g in charts]

    s, l = roots[1, 0], roots[1, 1]
    a, b = conj(m, s), conj(n, l)
    c, d = conj(n, a), conj(m, b)
    for z, Z, A, B, C, D in product(range(3), repeat=6):
        u = word(s[z], l[Z], a[A], b[B], c[C], d[D])
        check((u[0][2], u[1][3], u[0][3], u[5][6], u[4][6], u[3][6], u[2][3]) ==
              (sub(mul[z, Z], A), opp[A], sub(C, mul[z, A]), z, A, sub(mul[z, A], C), opp[z]),
              'split entries')
    for r, R1 in product(range(3), repeat=2):
        v = word(w, c[2], d[2], a[opp[r]], b[opp[R1]])
        check(tr(v)[6] == (1, 0, opp[r], 2, R1, sub(2, r), add[1, mul[r, R1]]), 'column')
    print('split coordinate grids 729 and 9')
    return (s, l, a, b, c, d), w, t


def fixed(u):
    # Read the entire projected lift map from 2-by-2 minors.
    def minor(i, j, p, q):
        return sub(mul[u[i][p], u[j][q]], mul[u[i][q], u[j][p]])

    for r, (i, j) in enumerate(pairs):
        for c, (p, q) in enumerate(pairs):
            z = minor(i, j, p, q)
            if c == 3:
                z = add[z, minor(i, j, 2, 4)]
            if r == 3:
                z = sub(z, minor(0, 6, p, q))
                if c == 3:
                    z = sub(z, minor(0, 6, 2, 4))
            if z != sig[u[r][c]]:
                return False
    return True


def coords(u):
    z = u[0][1]
    y = add[u[0][2], mul[z, sig[z]]]
    return sub(opp[u[0][3]], mul[y, z]), y, z


def upper(charts, t):
    s, l, a, b, c, d = charts
    middle = [matmul(a[r], b[sig[r]]) for r in K]
    bottom = [matmul(c[r], d[sig[r]]) for r in K]
    tail = [matmul(i, j) for i, j in product(middle, bottom)]
    mats = {}
    for r in K:
        # F(g)=l(r^9)s(r).  d=g^(-1)F(g) has d^9=1 and F(d)=d^(-1).
        g = matmul(s[r], l[sig[r]])
        delta = word(l[opp[sig[r]]], s[opp[r]], l[sig[r]], s[r])
        lift = word(g, *([delta]*5))
        check(fixed(lift), 'fixed representative')
        for h in tail:
            u = matmul(lift, h)
            point = x, y, z = coords(u)
            check(point not in mats and fixed(u), 'distinct fixed points')
            check(z == r and (opp[u[5][6]], u[4][6], u[3][6]) ==
                  (opp[z], sub(opp[y], mul[sig[z], z]), add[x, mul[y, z]]), 'Phi')
            mats[point] = u
    check(len(mats) == 27**3, 'U size')
    central = {u for u in mats.values() if matmul(u, t) == matmul(t, u)}
    check(central == set(middle) and len(central) == 27, 'centralizer')
    print('distinct fixed positive matrices 19683, t-centralized 27')
    return mats


def model_action(mats, w, t):
    inf = None
    points = list(mats) + [inf]
    ids = {x: i for i, x in enumerate(points)}
    cols = [tr(mats[x])[6] for x in mats] + [eye[0]]
    labels = {v: i for i, v in enumerate(cols)}
    check(len(labels) == 19684, 'point count')
    indices = tuple(range(len(points)))

    def perm(g):
        ans = []
        for v in cols:
            y = apply(g, v)
            a = inv[y[6] or y[0]]
            ans.append(labels[tuple(mul[b, a] for b in y)])
        check(len(set(ans)) == len(points), 'permutation')
        return tuple(ans)

    def compose(*seq):
        idx = indices
        for p in reversed(seq):
            idx = tuple(p[i] for i in idx)
        return idx

    S, T, Y, E = map(perm, (w, t, mats[0, 1, 0], mats[0, 0, 1]))
    ep = [compose(*([E]*j)) for j in range(10)]
    check(ep[9] == indices != ep[3], 'eta order')
    check(compose(S, S) == compose(T, T) == compose(Y, Y, Y) == indices, 'orders')
    for i, (x, y, z) in enumerate(mats):
        check(T[i] == ids[opp[x], y, opp[z]] and Y[i] == ids[x, add[y, 1], z], 't,Y')
        check(E[i] == ids[plus(x, y, sig[z], z, opp[mul[z, z]]),
                          sub(add[y, z], sig[z]), add[1, z]], 'eta product')

    def products(s):
        rows = [(compose(ep[3], Y), compose(ep[2], s, T, ep[3], Y)),
                (ep[3], compose(ep[8], Y, Y, s, ep[2], Y)),
                (compose(ep[5], Y), compose(ep[5], Y, s, T, E)),
                (compose(ep[7], Y), compose(ep[2], Y, s, ep[6]))]
        for p, rhs in rows:
            check(compose(s, p, s) == rhs, 'nine-point product in fixed group')

    products(S)
    rejected(products, T)
    check(S[ids[inf]] == ids[0, 0, 0], 'exchange zero')
    for r in K:
        x, y, z = points[S[ids[1, r, 0]]]
        v = inv[add[1, mul[r, sig[r]]]]
        check((opp[z], sub(opp[y], mul[z, sig[z]]), add[x, mul[y, z]]) ==
              (mul[add[1, r], v], mul[sig[r], v], opp[v]), 'exchange formula')
    print('19684 projective points, action of w,t,Y,eta and all four products OK')
    print('normalized exchange on the 27 m(r) OK')
    reconstruct(points, ids, S)


def reconstruct(points, ids, actual):
    """Use only T03's explicit formula, recurrences and lines until the final comparison."""
    zero = (0, 0, 0)
    b, k = {}, {}
    for z, w in product(K, repeat=2):
        b[z, w] = sub(mul[sig[z], w], mul[z, sig[w]])
        k[z, w] = plus(times(z, z, sig[w]), times(sig[z], z, w), times(2, sig[z], w, w))

    def translate(a, t):
        if t is None:
            return None
        x, y, z = a
        p, h, r = t
        return (add[add[x, p], add[mul[z, h], k[z, r]]],
                add[add[y, h], b[z, r]], add[z, r])

    def inverse(a):
        x, y, z = a
        return (sub(mul[y, z], x), opp[y], opp[z])

    def scalar(r, t):
        x, y, z = t
        return (mul[power(r, 11), x], mul[power(r, 10), y], mul[r, z])

    axis = [(0, h, 0) for h in K] + [None]
    known = {zero: None, None: zero}
    for x in range(1, 27):
        known[0, x, 0] = (0, opp[inv[x]], 0)
    for r in K:
        v = inv[add[1, mul[r, sig[r]]]]
        z = opp[mul[add[1, r], v]]
        y = sub(opp[mul[sig[r], v]], mul[z, sig[z]])
        x = sub(opp[v], mul[y, z])
        for h in range(1, 27):
            known[scalar(h, (1, r, 0))] = scalar(inv[h], (x, y, z))
    check(len(known) == 730, 'initial exchange values')
    for x, y, r in product(range(1, 27), K, K):
        a = (x, y, 0)
        point = translate((0, r, 0), known[a])
        if r:
            h = (0, opp[inv[r]], 0)
            image = translate(h, known[scalar(power(r, 8), translate(h, a))])
        else:
            image = a
        check(known.setdefault(point, image) == image, 'extension to Omega1')
    check(len(known) == 28+9828, 'known orbit sizes')
    sline = sorted(p for p, y in known.items() if p == y)
    w = (0, 1, 1)
    tsline = [w]+[translate(w, known[2, opp[x], 0]) for x in K]
    check(len(sline) == len(set(tsline)) == 28, 'seed line sizes')

    # Normalize at the first point of each ordered pair on a scaled seed line.
    # Squares represent K^*/{1,-1}. The t-line accounts for all X-differences.
    def pencil(seeds):
        rows = [axis]
        through = {p: axis for p in axis if p != zero}
        for r in sorted({mul[x, x] for x in K if x}):
            for base in seeds:
                L = [scalar(r, p) for p in base]
                for a in L:
                    u = inverse(a)
                    line = [translate(u, p) for p in L]
                    check(zero in line and len(set(line)) == 28, 'line normalization')
                    for p in line:
                        if p != zero:
                            check(p not in through, 'difference overlap')
                            through[p] = line
                    rows.append(line)
        check(len(rows) == 729 and len(through) == 19683, 'pencil partition')
        return rows, through

    rows, through = pencil((sline, tsline))
    rejected(pencil, (sline, sline))

    def line(a, b):
        if a is None:
            return line(b, a)
        d = translate(inverse(a), b)
        return {translate(a, p) for p in through[d]}

    missing = [p for p in points if p not in known]
    recovered = {}
    for a in missing:
        first = None
        for L in rows:
            pair = []
            for v in L:
                p = translate(a, v)
                if p in known:
                    pair.append(known[p])
                    if len(pair) == 2:
                        break
            if len(pair) < 2:
                continue
            image = line(*pair)
            if first is None:
                first = image
            else:
                cross = first & image
                check(len(cross) == 1, 'line intersection')
                recovered[a] = cross.pop()
                break
    check(len(recovered) == len(missing) == 9828, 'recovered images')
    known.update(recovered)
    check(tuple(ids[known[p]] for p in points) == actual, 'reconstructed action')
    print('from 730 formula values to 9856 by recurrence, 729 lines through zero')
    print('remaining 9828 images recovered by intersections, exact match')


def main():
    raw = coefficient_file.read_bytes()
    check(sha256(raw).hexdigest() == digest, 'G2 source')
    row = json.loads(raw)['G2']
    roots = evaluate(row)
    interpolate(row, roots)
    rejected(interpolate, row, roots, 1)
    damaged = json.loads(raw)['G2']
    damaged['roots'][2][3][1][2] = 1
    rejected(interpolate, row, evaluate(damaged))
    charts, w, t = split(roots)
    check(fixed(w) and fixed(t) and not fixed(charts[0][1]), 'fixedness controls')
    model_action(upper(charts, t), w, t)
    print('negative controls 5 OK')


if __name__ == '__main__':
    main()
