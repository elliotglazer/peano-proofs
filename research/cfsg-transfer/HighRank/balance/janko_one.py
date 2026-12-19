"""Exact finite checks for JankoOrder.md and JankoModule.md.

Python 3.10+, no external input. No character table or group package.
Each list is first constructed by a full search and then checked.
"""
from itertools import combinations, combinations_with_replacement, permutations, product
from math import isqrt, prod


def check(condition, why):
    if not condition:
        raise ValueError(why)


def pair(s, M, j):
    # x+y=M, xy=j^2 s (M-1)/(s-900+900/j)
    c = s - 900 + 900 // j
    if not c:
        return None
    b, rem = divmod(j*j*s*(M-1), c)
    disc = M*M-4*b
    if rem or disc < 0 or isqrt(disc)**2 != disc:
        return None
    x = (M-isqrt(disc))//2
    y = M-x
    if x*y != b:
        return None
    for u in (x, y):
        if (u-j) % 8 or u*(u-j) <= 0 or u*(u+7*j) < 0:
            return None
    return x, y


def index_data():
    out = []
    for s in range(30, 8401, 30):
        for M in range(-s, s+1):
            if M % 8 != 2 or M == 2 or s % M:
                continue
            y, z = M-1, s//M
            if y*z <= 0:
                continue
            a, b = pair(s, M, 5), pair(s, M, -3)
            if a and b:
                out.append((s, M, z, y*z, a, b))
    print("index test", out)
    check(out == [(1470, -14, -105, 1575, (-35, 21), (-35, 21)),
                  (1470, 210, 7, 1463, (77, 133), (77, 133))], "index list")
    good = [row for row in out if row[3] % 3 or row[3] % 27 == 0]
    check(len(good) == 1, "3-part")
    _, M, _, r, a, b = good[0]
    return r*120, (1, M-1, *a, *b, *b)


def normalizers(n):
    primes = (3, 5, 7, 11, 19)
    opts = []
    for p, ratios in zip(primes, ((2,), (2,), (3, 6), (2, 5, 10), (2, 3, 6)), strict=True):
        candidates = []
        for a in ratios:
            for j in range(5):
                for others in combinations([l for l in primes if l != p], j):
                    c = p*prod(others)*(2 if p < 7 else 1)
                    if n % (a*c) == 0 and n//(a*c) % p == 1:
                        candidates.append((c, a))
        opts.append(candidates)
    out = []
    for t in product(*opts):
        if all((t[i][0] % primes[j] == 0) == (t[j][0] % primes[i] == 0)
               for i, j in combinations(range(5), 2)):
            out.append(t)
    print("centralizer and automizer", out)
    check(set(out) == {((c, 2), (e, 2), (7, 6), (u, 10 if u == 11 else 2),
                        (v, 6 if v == 19 else 2))
                       for c, v in ((30, 19), (570, 57))
                       for e, u in ((30, 11), (330, 55))}, "normalizer list")


def centered(d, p):
    return (d+p//2) % p - p//2


def degrees(n, primary):
    rem = n - sum(d*d for d in primary)
    div = [u for u in range(1, isqrt(rem)+1) if n % u == 0]
    answer, tested = [], 0
    for v in div:
        if v % 8 != 4:
            continue
        for tail in combinations_with_replacement([u for u in div if u % 8 == 0], 5):
            if 2*v*v + sum(d*d for d in tail) != rem:
                continue
            tested += 1
            D = primary + (v, v) + tail
            if all(sum(centered(d, p)**2 for d in D) == p and
                   sum(d*centered(d, p) for d in D) == 0 for p in (7, 11)):
                answer.append(D)
    print("degree test", tested, answer)
    check(len(answer) == 1, "degree uniqueness")
    return answer[0]


# X^2=1-X. A row on H is (degree, t, t3, t5.a, t5.b, 3, 5.a, 5.b)
# with (a,b) denoting a + b X. The other 5-class is the quadratic conjugate.
def trace_pair(a, b, c, d):
    return 2*a*c-a*d-b*c+3*b*d


local = [(1, 1, 1, 1, 0), (3, -1, 0, 0, -1), (3, -1, 0, 1, 1),
         (4, 0, 1, -1, 0), (5, 1, -1, 0, 0)]


def valid(row):
    d, t, h, w, u, z, a, b = row
    if d < 7:
        return False
    for s in (-1, 1):
        for e, i, j, x, y in local:
            m = (e*(d+s*t)+15*i*(1+s)*t+20*j*(z+s*h)
                 +12*trace_pair(a+s*w, b+s*u, x, y))
            if m < 0 or m % 120:
                return False
    return True


def possibilities(row):
    d, t, h, w, u = row
    known = (d*d+1463*t*t+29260*h*h+17556*trace_pair(w, u, w, u)
             +25080*centered(d, 7)**2+15960*centered(d, 11)**2)
    for z, a, b in product(range(-5, 6), repeat=3):
        if (z-d) % 3 or (z-h) % 2 or (a+2*b-d) % 5 or (a-w) % 2 or (b-u) % 2:
            continue
        if known+5852*(z*z+trace_pair(a, b, a, b)) > 175560:
            continue
        if valid(row+(z, a, b)):
            yield row+(z, a, b)


def rows(D):
    part = [D[10:12], D[8:10], D[12:15], (D[3], D[5], D[7])]
    check(part == [(56, 56), (76, 76), (120, 120, 120), (133, 133, 133)], "row degrees")
    ans = [(1, 1, 1, 1, 0, 1, 1, 0)]
    for row in ((56,0,0,0,0), (76,4,1,-1,0), (76,-4,-1,1,0), (120,0,0,0,0),
                (133,5,-1,0,0), (133,-3,0,0,1), (133,-3,0,-1,-1)):
        found = list(possibilities(row))
        check(len(found) == (2 if row[0] == 56 else 1), "restriction count")
        ans.extend(found)
    check(ans[1][-2:] == (0, -2) and ans[2][-2:] == (2, 2), "56 conjugates")
    print("H rows", ans)
    return ans


def paths(rows):
    # Labels 0..8 ordered as printed. The three 120 rows have identical restrictions.
    count, survivors = 0, []
    for plus in permutations((1, 2, 6, 7, 8)):
        for minus in sorted(set(permutations((3, 4, 5, 5, 5)))):
            count += 1
            word = (0,)+sum(zip(minus, plus, strict=True), ())
            edges = [rows[0]]
            for i in word[1:-1]:
                e = tuple(a-b for a, b in zip(rows[i], edges[-1], strict=True))
                if not valid(e):
                    break
                edges.append(e)
            else:
                if edges[-1] == rows[word[-1]]:
                    survivors.append((word, edges))
    print("path test", count, len(survivors))
    check(count == 2400 and len(survivors) == 6, "path count")
    for word, edges in survivors:
        e = edges[6]
        print("".join(map(str, word)), tuple(row[0] for row in edges), e)
        check(e[0] == 7 and e[1] == -1 and e[-2:] in ((0, 1), (-1, -1)), "degree seven")


def mutation_tests(rows):
    check(pair(1470, 210, 5) == (77, 133), "pair baseline")
    check(pair(1470, 218, 5) is None and pair(1200, 2, -3) is None, "pair rejection")
    bad = rows[3][:-1]+(rows[3][-1]+1,)
    check(valid(rows[3]) and not valid(bad), "H rejection")
    check(not list(possibilities((76,4,-1,-1,0))), "even column rejection")
    print("mutation tests passed")


if __name__ == "__main__":
    n, first = index_data()
    check(n == 175560 and sum(x*x for x in first) == 114536, "order or initial degrees")
    normalizers(n)
    table = rows(degrees(n, first))
    paths(table)
    mutation_tests(table)
