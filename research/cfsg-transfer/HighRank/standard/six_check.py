"""Independent checks on SixCentral, SixThree, SixSpace.  Standard Python.
No ambient group is identified by this test.  The papers prove necessity.
"""
from collections import Counter
from itertools import product, combinations

def check(ok):
    if not ok:
        raise ArithmeticError("inconsistent local calculation")

# Two by two matrices over F3, row major.
F = range(3)
D = list(product(F, repeat=4))
o = D[0]
i = (1, 0, 0, 1)
n = (2, 0, 0, 2)

def det(a):
    return (a[0]*a[3] - a[1]*a[2]) % 3

def mul(a, b):
    x, y, z, w = a
    e, f, g, h = b
    return ((x*e + y*g) % 3, (x*f + y*h) % 3,
            (z*e + w*g) % 3, (z*f + w*h) % 3)

def neg(a):
    return tuple((-x) % 3 for x in a)

def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))

gl = [a for a in D if det(a)]
check(len(gl) == 48)
# 2-by-2 block matrices over F3, canonical representative modulo +-I.
def canon(a):
    return min(a, tuple(neg(x) for x in a))

def times(a, b):
    return canon(tuple(add(mul(a[r], b[c]), mul(a[r+1], b[c+2]))
                       for r in (0, 2) for c in (0, 1)))

I = canon((i, o, o, i))
t = canon((o, n, i, o))
z = canon((i, o, o, n))

def invol(a):
    return a != I and times(a, a) == I

def red(a):
    # Noncentral order-two class lifting to order four.
    return add(mul(a[0], a[0]), mul(a[1], a[2])) == n

def has_power(a, c):
    b = a
    for _ in range(100):
        if b in (I, c):
            return b == c
        b = times(b, a)
    raise ArithmeticError("unexpected element order")

def det4(m):
    # Actual determinant, by expansion along the first two rows.
    a, b, c, d = m
    u = [(a[r], a[r+2]) for r in (0, 1)] + [(b[r], b[r+2]) for r in (0, 1)]
    v = [(c[r], c[r+2]) for r in (0, 1)] + [(d[r], d[r+2]) for r in (0, 1)]
    val = 0
    for j, k in combinations(range(4), 2):
        r, s = [x for x in range(4) if x != j and x != k]
        val += (-1)**(j+k+1) * det(u[j]+u[k]) * det(v[r]+v[s])
    return val % 3

# Centralize z or t projectively: preserve/exchange eigenspaces,
# or commute/anticommute with the operator squaring to -I.
hz = {canon(m) for a in gl for b in gl if det(a) == det(b)
      for m in ((a, o, o, b), (o, a, b, o))}
ht = {canon(m) for a in D for b in D
      for m in ((a, b, neg(b), a), (a, b, b, neg(a))) if det4(m) == 1}

def report(h, c, expect):
    check(all(det4(a)==1 and times(c,a)==times(a,c) for a in h))
    r, s = [], []
    for a in h:
        if invol(a):
            (r if red(a) else s).append(a)
    m = sum(has_power(times(a,b), c) for a in r for b in s)
    print("local order, red, other, products", len(h),len(r),len(s),m)
    check((len(h),m) == expect)
    return m

nt = report(ht,t,(2880,3285))
nz = report(hz,z,(1152,792))
order = nt*len(hz)+nz*len(ht)
check(order == 6065280)
# Larger proposed quotient.  Its odd-order counts are 1+20+24.
n5 = 120*(1+20+24)+4*15**2*2*4*6
bad = 28800*nt+2880*n5
check(bad == 234576000 and bad == 181*2**7*3**4*5**3)
choices = [2**a*3**b*5**c for a in range(8) for b in range(5) for c in range(4)
           if (2**a*3**b*5**c)%181 == 1]
check(sorted(choices) == [1,32400] and bad//32400 == 181*40 and 180%8 != 0)
print("rejected order, Sylow choices", bad,choices)

# Mixed 3-centralizer calculation in compatible matrix coordinates.
# j is the order-three upper shear. diag(j,j) commutes with t and z.
j = (1,1,0,1)
y = canon((j,o,o,j))
def cen(h,a):
    return {g for g in h if times(g,a)==times(a,g)}
hty = cen(ht,y)
hzy = cen(hz,y)
report(hty,t,(72,36))
report(hzy,z,(36,9))
check(len(cen(hz,canon((j,o,o,i)))) == 72)
print("order",order)

# Intersect the order constraints before forming the ternary geometry.
possible = [(m,k) for m in range(16,29) for k in range(3)
            if order % (81*24*m) == 0 and (12*m) % (3**k) == 0
            and 24 <= 12*m//(3**k) <= 80-2*m]
check(possible == [(24,2)])

R = {tuple(mul(mul(u,a),v) for a in D)
     for u in gl for v in gl if det(u) == det(v)}
check(len(R) == 576)
for e in (0,1,2):
    orbit = {a for a in D if det(a) == e and a != o}
    rep = D.index(min(orbit))
    check({p[rep] for p in R} == orbit)
    check(len(orbit) == (32,24,24)[e])
    check(sum(p[rep] == D[rep] for p in R) == (18,24,24)[e])
x = (1,0,0,0)
u = (0,1,0,0)
v = (0,0,1,0)
w = (0,0,0,1)
upper = {(1,a,0,1) for a in F}
lower = {(1,0,b,1) for b in F}
shears = [tuple(mul(mul(l,a),r) for a in D) for l in upper for r in lower]
check(len(set(shears))==9 and set(shears) <= R)
check({a for a in D if all(p[D.index(a)] == a for p in shears)} == {o,x,neg(x)})
check({add(p[D.index(w)],neg(w))[1:3] for p in shears} == set(product(F,repeat=2)))
print("m,j and faithful action size", possible,len(R))

# Quaternion operators and affine directions.
I1 = (0,1,2,0)
I2 = (1,1,1,2)
I3 = mul(I1,I2)
check(mul(I2,I1)==neg(I3) and mul(I1,I1)==mul(I2,I2)==n)
check({mul(mul(j,a),mul(j,j)) for a in [I1,I2,I3,neg(I1),neg(I2),neg(I3)]}
      == {I1,I2,I3,neg(I1),neg(I2),neg(I3)})
check(mul(j,I1) not in {mul(a,j) for a in [I1,neg(I1)]})

def dot(x,y):
    return sum(a*b for a,b in zip(x,y)) % 3

lines = [a for a in D if a < neg(a)]
planes = [{a for a in lines if not dot(a,b)} for b in lines]
check(len(lines)==len(planes)==40 and all(len(p)==13 for p in planes))
check(all(len(p&q)==4 for p,q in combinations(planes,2)))
aff = {a for a in lines if a[0]==1}
cuts = {frozenset(a[1:] for a in p&aff) for p in planes if p&aff}
check(len(aff)==27 and len(cuts)==39)
f3 = set(product(F,repeat=3))
check(cuts == {frozenset(a for a in f3 if dot(a,b)==c)
               for b in f3 if b<neg(b) for c in F})
check(order == 40*26*8*3**6 == 80*78*72*54//4)
print("points, affine points, affine planes",len(lines),len(aff),len(cuts))
