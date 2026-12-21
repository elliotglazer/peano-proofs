"""Second integer calculation for the bound on unit pairs. No NumPy needed."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement as words
from math import comb, isqrt, ceil
from integer import S, W, R, H, B, N, M, K, D, L, DEG, T, up, angles, counts


def bases():
    ans = []
    usable = excluded = 0
    for i in range(N):
        j = i+1
        c, C = S*(D*D-j*j)//(D*D+j*j), up(S*(D*D-i*i), D*D+i*i)
        a, A = 2*S*D*i//(D*D+i*i), up(2*S*D*j, D*D+j*j)
        p, P = a*R//S, up(A*(R+1), S)
        h, k = c-W, C-W
        l, u = 3*h//2, up(3*k, 2)
        z, Z = S*(4*D+1100*i)//(100*D), up(S*(4*D+1100*j), 100*D)
        weight = h*(S+c)//S
        boxes = []
        for m in range(-M//2, M//2):
            x = min(h*m, k*m)//M
            y = up(max(h*(m+1), k*(m+1)), M)
            f, g = W//2-up(P, 2)+x, W//2-p//2+y
            b = min(Z, 3*W-2*S-f)
            q0 = max(x-up(C-p, 2), -y-up(C+P, 2), -b-u)
            q1 = min(y+up(C-p, 2), -x+up(C+P, 2), b-l)
            if 2*f >= 3*W-2*S:
                q1 = q0
            # Common strip in Y and its intersection with the smaller disk.
            t0 = max(y-(c-P)//2, -x-(c+p)//2)
            t1 = min(x+(c-P)//2, -y+(c+p)//2)
            if 2*g < 3*W-2*S:
                b = min(z, 3*W-2*S-g)
                v = isqrt(3*(S*S-(g+W//2)**2))-W//2
                excluded += weight*max(0, min(t1, b-u, v-u)-max(t0, -b-l, -v-l))
            usable += up(k*(S+C), S)*max(0, q1-q0)
            boxes.append((W+x-up(C, 2), W+y-c//2, t0, t1, q0, q1))
        pair = [(x, y, lo, hi, e, f, -ff, -ee)
                for (x, y, lo, hi, e, f), (_, _, _, _, ee, ff) in zip(boxes, reversed(boxes))]
        ans.append((c, C, a, A, p//2, up(P, 2), weight,
                    min(b[0] for b in boxes), max(b[1] for b in boxes),
                    min(b[2] for b in boxes), max(b[3] for b in boxes), pair))
    volume = Q((usable-excluded)*H, B*D*M*S*S)
    assert volume == Q(15468435124257179, 44952978063360000) < Q(345, 1000)
    return ans


def overlap(rows, x, X, y, Y):
    left = right = both = 0
    for c, C, a, A, lo, hi, w, x0, x1, y0, y1, pair in rows:
        f = x*(c if x >= 0 else C)//S - up(Y*(A if Y >= 0 else a), S)
        g = up(X*(C if X >= 0 else c), S) - y*(a if y >= 0 else A)//S
        # Only one of the disjoint horizontal strips can meet this row.
        shift = 2*W if x0+f > W//2 else 0
        if x1+g < shift-W//2 or x0+f > shift+W//2:
            continue
        assert shift or x1+g < 2*W-W//2
        f -= shift
        g -= shift
        lower = x*(a if x >= 0 else A)//S + y*(c if y >= 0 else C)//S
        upper = up(X*(A if X >= 0 else a), S) + up(Y*(C if Y >= 0 else c), S)
        r = hi-lower*(R if lower >= 0 else R+1)//S-W
        s = lo-up(upper*(R+1 if upper >= 0 else R), S)+W
        h = max(0, x0+f, -x1-g)
        if y1 <= r+h or y0 >= s-h or s-r <= 2*h:
            continue
        b1 = b2 = b3 = 0
        for p, q, j, k, v, V, z, Z in pair:
            d = max(-f-p, g+q)
            if d > W//2:
                continue
            u = max(j, r+d)
            t = min(k, s-d)
            if t <= u:
                continue
            # Remove outer regions in which one or both completions could occur.
            e1 = max(u, v)
            f1 = min(t, V)
            e2 = max(u, z)
            f2 = min(t, Z)
            b1 += t-u-max(0, f1-e1)
            b2 += t-u-max(0, f2-e2)
            b3 += t-u-max(0, min(f1, f2)-max(e1, e2))
        left += w*b1
        right += w*b2
        both += w*b3
    return left, right, both


def endpoint(path):
    lines = path.read_text(encoding='ascii').splitlines()
    assert lines[0] == 'left right both' and len(lines) == L+1
    rows = bases()
    raw = [overlap(rows, *a) for a in angles()]
    table = []
    for i, (p, q) in enumerate(zip(raw, reversed(raw)), 1):
        v = tuple((a+b)*H*H//(2*D*M*S*S*B) for a, b in zip(p, (q[1], q[0], q[2])))
        assert tuple(map(int, lines[i].split())) == v, i
        table.append(v)
    print(3*len(table), 'endpoint entries agreed.', flush=True)
    return table


def directions(z, e):
    def one(i, j):
        offsets = [(b-a-2)*60*K for a in range(T[i]) for b in range(j+1)]
        extras = [(0 if a == 0 and i < 5 else 1 if a == i and i < 5 else 2,
                   (b-a)*60*K) for a in range(i+1) if i for b in range(j+1)]
        price = [sum(z[(h+x) % L] for x in offsets) for h in range(L)]
        gain = [sum(e[(h+x) % L][m] for m, x in extras) for h in range(L)]
        if i == j:
            assert price[0] == price[-1] == 0
        return price, gain
    for i, j in words(range(6), 2):
        a, b = one(i, j)
        c, d = one(j, i)
        yield (i, j), ([x+y for x, y in zip(a, reversed(c))],
                       [x+y for x, y in zip(b, reversed(d))])


def nodes(v, d, count):
    values = [x-y//(2*count-2) for x, y in zip(v, d)] if count else v
    b = [max(values[g*K-1], values[g*K]) for g in DEG]
    error = []
    for g in DEG:
        p, q = b[g], b[(g+1) % 360]
        m = max(K*values[g*K+t]-p*(K-t)-q*t for t in range(K))
        error.append(max(0, up(m+max(0, p-q), K)))
    grid = [n+max(error[g], error[g-1]) for g, n in enumerate(b)]
    for i, bound in enumerate(values):
        g, pos = divmod(i, K)
        a, c = grid[g], grid[(g+1) % 360]
        assert a*(K-pos)+c*pos+min(0, c-a) >= K*bound
    return grid


def optimum(grid, size):
    single = {ij: max(y) for ij, y in grid.items()}
    if size == 2:
        return single
    pair, triple = {}, {}
    for i, j, k in words(range(6), 3):
        a, b, c = grid[i, j], grid[i, k], grid[j, k]
        p = [max(b[t]+c[t-u] for t in DEG) for u in DEG]
        pair[i, j, k] = p
        triple[i, j, k] = max(a[u]+p[u] for u in DEG)
    if size == 3:
        return triple
    assert size == 4
    out = {}
    for i, j, k, l in words(range(6), 4):
        a, b, c = grid[i, j], grid[i, k], grid[j, k]
        d, e, f = grid[i, l], grid[j, l], grid[k, l]
        p, q, r = pair[i, j, l], pair[i, k, l], pair[j, k, l]
        md, me, mf = single[i, l], single[j, l], single[k, l]
        best = a[0]+b[0]+c[0]+d[0]+e[0]+f[0]
        for u in DEG:
            x = p[u]+mf
            for v in DEG:
                base = a[u]+b[v]+c[v-u]
                if base+min(x, q[v]+me, r[v-u]+md) > best:
                    best = max(best, base+max(d[t]+e[t-u]+f[t-v] for t in DEG))
        out[i, j, k, l] = best
    return out


def angles_maximum(path, z, e):
    joint = dict(directions(z, e))
    rows = []
    tables = {}
    for k in (2, 3, 4, 6, 9, 15, 0):
        grid = {ij: nodes(v, d, k) for ij, (v, d) in joint.items()}
        tables[k] = optimum(grid, min(k or 4, 4))
        for word, m in sorted(tables[k].items()):
            rows.append(str(k)+' '+''.join(str(j+1) for j in word)+' '+str(m))
    assert len(rows) == 707 and path.read_text(encoding='ascii').splitlines() == rows
    print('707 signed maxima agreed.', flush=True)
    return tables


def interpolation(k, tables):
    if k in tables:
        return tables[k]
    p = max(i for i in tables if 1 < i < k)
    q = min((i for i in tables if i > k), default=0)
    x, y, z = Q(1, p-1), Q(1, k-1), Q(1, q-1) if q else 0
    weight = (y-z)/(x-z)
    assert 0 < weight < 1 and x*weight+z*(1-weight) == y
    return {w: ceil(weight*n+(1-weight)*tables[q][w]) for w, n in tables[p].items()}


def prices(path, one, both, tables):
    assert 2*one >= both and both+2*34500000 <= 107400000
    terms = {k: [(tuple(Counter(w).items()), m) for w, m in interpolation(k, tables).items()]
             for k in range(2, 43)}
    ans = {}
    cases = 0
    for d in range(5, 43):
        best = 0
        for n in counts(d):
            cases += 1
            k = sum(n)
            t = sum(a*b for a, b in zip(T, n))
            base = 2*one*(d-n[0]-t)+both*(2*t-d+n[0])
            extra = 0
            for idx, v in terms.get(k, ()):
                a = 1
                for i, p in idx:
                    if n[i] < p:
                        a = 0
                        break
                    a *= comb(n[i], p)
                extra += a*v
            freq = comb(k-2, 2) if k >= 4 else 1
            best = max(best, up(base*freq+2*min(extra, freq*t*34500000), 200000*freq))
        ans[d] = best
    assert 'degree prices in thousandths '+' '.join(map(str, ans.values())) in path.read_text(encoding='ascii').splitlines()
    assert cases == 41011
    print(cases, 'discounted stars agreed.', flush=True)
    ans.update((d, 537*d) for d in range(43, 93))
    return ans


def degree_cap(n, r):
    return min((r*(r-1)+n*j*(j+1)//2)//j for j in range(1, 17))


def largest(n, price):
    # Keep prefix length and excess over degree five. At threshold i
    # admit every prefix whose last excess is at least i.
    cap = (n-1)//2-5
    total = 930-5*n
    prev = [[0] for _ in range(cap+1)]
    best = n*price[5] if degree_cap(n, n) >= 5*n else 0
    for r in range(1, n+1):
        upto = min(total, degree_cap(n, r)-5*r)
        high = min(len(prev)-1, upto//r)
        if high < 1:
            break
        bad = -10**9
        new = [None]*(high+1)
        front = [bad]*(upto+1)
        for i in range(high, 0, -1):
            row = front.copy()
            before = prev[i]
            val = price[i+5]
            for j in range(i*r, min(upto+1, len(before)+i)):
                cand = before[j-i]+val
                if cand > row[j]:
                    row[j] = cand
            new[i] = front = row
        best = max(best, max(front)+(n-r)*price[5])
        prev = new
    return best


def degree_bound(price):
    results = [(largest(n, price), n) for n in range(11, 187)]
    high, n = max(results)
    assert high == 250786 and n == 98 and len(results) == 176
    def upper(m):
        return Q(10270161*m, 10**9)+Q(1779531*high, 2*10**12)
    assert upper(465) == Q(4998765595683, 10**12) < 5 < upper(466)
    print('Maximum 250786 at 98. Bound', upper(465), '< 5. Rejected m = 466.', flush=True)


def check(folder, profile):
    one, both, z = profile
    e = endpoint(folder/'endpoint.dat')
    a = angles_maximum(folder/'maxima.txt', z, e)
    degree_bound(prices(folder/'degrees.txt', one, both, a))
