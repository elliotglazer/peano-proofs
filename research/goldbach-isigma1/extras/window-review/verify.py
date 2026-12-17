"""Independent exact checks of both versions of the energy calculation.

Run python3 -I -B verify.py with Python 3.9 or later.
There is no input file. All constants below are copied or derived in review.md.
"""
from fractions import Fraction as F
from math import gcd, isqrt


def require(cond, where):
    if not cond:
        raise ValueError(where)


def rationals(data):
    return [F(x) for x in data.split()]


# Generate squarefrees by increasing tuples of distinct primes.
limit = 65536
prime = [True]*(limit+1)
prime[0] = prime[1] = False
for a in range(2, isqrt(limit)+1):
    if prime[a]:
        for b in range(a*a, limit+1, a):
            prime[b] = False
p = [i for i in range(limit+1) if prime[i]]
squarefree = {}


def tuples(q, f, mu, start):
    require(q not in squarefree, q)
    squarefree[q] = f, mu
    for i in range(start, len(p)):
        if q*p[i] > limit:
            break
        tuples(q*p[i], f*(p[i]-1), -mu, i+1)


tuples(1, 1, 1, 0)
require(len(squarefree) == 39844, len(squarefree))
ends = (32, 128, 625, 1024, 2048, 4096, 16384, 65536)
expected = (4765887, 1406158, 1600806, 492703, 689683, 693792, 1382752, 1371952)
H = rationals("4.76 1.40 1.60 .49 .68 .69 1.38 1.37")
d = rationals(".05 .10 .19 .30 .25 .19 .25 .41")
start = 1
for i, end in enumerate(ends):
    fs = [squarefree[q][0] for q in range(start, end+1) if q in squarefree]
    total = sum(10**6//v for v in fs)
    require(total == expected[i] and total >= H[i]*10**6, end)
    print("integer row", start, end, len(fs), total)
    start = end+1

# Verify the signed average at exact roots by polynomial division.
def rem(f, g, divide=False):
    r = list(f)
    q = [0]*(len(f)-len(g)+1)
    require(g[-1] == 1, "nonmonic divisor")
    for i in range(len(q)-1, -1, -1):
        q[i] = r[i+len(g)-1]
        if q[i]:
            for j, y in enumerate(g):
                r[i+j] -= y*q[i]
    if divide:
        require(not any(r), "nonexact quotient")
        return q
    return r


phi = {}
for q in range(1, 106):
    f = [-1]+[0]*(q-1)+[1]
    for u in range(1, q):
        if not q % u:
            f = rem(f, phi[u], True)
    phi[q] = f
    if q in squarefree:
        require(len(f)-1 == squarefree[q][0], q)


def ram_ok(q, m, value):
    f = [0]*q
    s = squarefree.get(q, (0, 0))[1]
    for u in range(q):
        if gcd(u, q) == 1:
            f[u*m % q] += s
    f[0] -= value
    return not any(rem(f, phi[q]))


tests = 0
for q in range(1, 106):
    if q not in squarefree:
        continue
    for a in p:
        if a > 31:
            break
        m = a
        while m <= 128:
            require(ram_ok(q, m, 1-a if q % a == 0 else 1), (q, m))
            tests += 1
            m *= a
print("prime-power identities modulo cyclotomic polynomials", tests)
require(not ram_ok(4, 2, -1) and not ram_ok(6, 6, 1-2-3) and ram_ok(6, 6, 2),
        "squareful denominator or non-prime-power argument")
print("rejected squareful and non-prime-power extensions")

# Estimates with common energy coefficients in both versions.
require(2*limit**2 < 2**37 and 62*918*limit < 2**37, "separation")
require((F(".0032")/25+F(limit*31, 2**37))*F("6.4")<F(".001"), "central gap")
require(F(".999")**2*(F(1, 2)-F(1, 2)/F("3.14159")**2)>F(".448"),
        "central integral")
require(F("1.001")/2*(1-F(".35")/30) < F(".495"), "energy coefficient")

# Optional analytic version. Verify each local bound by the endpoint test.
c = F(".001535")
a = F(".0016")
require((F(".321")*F(".00189"))**2*F("6.4") < c*c, "root coefficient")
xx = (8, 32, 128, 625, 16384, 40000, 65536)
dd = rationals(".03 .05 .10 .182 .24 .32 .40")
hh = rationals("2.16 4.25 5.82 7.41 10.72 11.58 12.11")


def cost(q, r, bound):
    y = bound-a-r
    return y > 0 and c*c*q < y*y


for i in range(4):
    require(cost(xx[i], F(".0002"), dd[i]/F("4.5")), ("major", i))
require(F("4.5")*F(".042") < dd[4], "last major")
for i in (2, 3, 4):
    require(cost(min(xx[i], 918), F(".08"), dd[i]), ("minor", i))
require(5*480>2310 and 2310*13>16384 and 6*5760>30030 and 30030*17>limit,
        "totient")
for x in (25, 128):
    require(c*x+a+F(5, x)<dd[4], ("convex endpoint", x))
for i in (5, 6):
    require(cost(xx[i], F(180, xx[i-1]), dd[i]), ("last minor", i))
print("seven local allowances verified")
log2, log3, log5 = rationals(".693 1.09 1.60")
e0, e1 = rationals("2.71828 2.71829")
require(e1/F(".91")<3 and e1**2/(1+F(".4")+F(".08"))<5, "logs")
for i, (u, v) in enumerate(((3, 0),(5, 0),(7, 0),(0, 4),(14, 0),(6, 4),(16, 0))):
    require(2**u*5**v == xx[i], "factorization")
    h = u*log2+v*log5+F(1, 2)+log2/2+log3/6-F(15, 2*xx[i])
    require(h > hh[i], ("analytic cumulative", i))
    print("analytic row", xx[i], "slack", h-hh[i])

# Check positive savings in only the two rows where applied.
direct = F("2.60")/e1**2-F(".0012")-F(".00078")-F(".0015")
rows = (".528 .495 26.5 4.49456 4.49680 4.49 .162 .96",
        ".47 .495 30 3.77710 3.79442 3.77 .17 .97",
        ".30 .507 30 0 0 0 .19 1")
for i, params in enumerate(rows):
    D, C, L, w1, w2, w, left, z = rationals(params)
    if i < 2:
        require(D>max(d) and D>max(dd), i)
        require(sum((D-t)*h for t, h in zip(d, H)) == w1, "printed bands")
        savings = sum((j-k)*h for j, k, h in zip(dd[1:]+[D], dd, hh))
        require(dd == sorted(dd) and savings == w2, "analytic bands")
        require(min(w1, w2) > w, "floor")
    else:
        require(w==0 and D < max(d), "no reservation for last row")
    lower = direct-D*C+F(".445")*w/L
    threshold = 4*(z*F(".694"))**3/e0**2
    require(lower > left > threshold, "count")
    print("count row", i+1, "prior to rounding", lower,
          "rounded margin", left-threshold)
print("all comparisons passed")
