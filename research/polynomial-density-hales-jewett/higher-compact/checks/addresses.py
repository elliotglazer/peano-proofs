"""HC-X1. Finite spectral and character controls for the compact calculations.

Only integer arithmetic in Z[omega], omega^2 = -1-omega. Matrices below are
unnormalized kernels acting by conditional integration (divide by 3).
"""
from itertools import product

Z, I = (0, 0), (1, 0)
def root(a):
    return (I, (0, 1), (-1, -1))[a % 3]

def conj(z):
    a, b = z
    return a - b, -b

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, b*c+a*d-b*d

def add(l):
    terms = list(l)
    return sum(z[0] for z in terms), sum(z[1] for z in terms)

def scale(n, z):
    return n*z[0], n*z[1]

def inner(f, g):
    return add(mul(z, conj(w)) for z, w in zip(f, g))

def outer(f, g):
    return [[mul(z, conj(w)) for w in g] for z in f]

def apply(M, f):
    return [add(mul(z, w) for z, w in zip(row, f)) for row in M]

def avg(x):
    a, b = add(x)
    assert a % 3 == 0 and b % 3 == 0
    return a//3, b//3

def project(M):
    return [[avg(M[(x+h)%3][(y+h)%3] for h in vals)
             for y in vals] for x in vals]

vals = range(3)
E = list(product(vals, repeat=2))
characters = [[root(j*x) for x in vals] for j in vals]
coeff = [[(1,2), (2,1), (3,-1)], [(0,2), (-2,1), (2,4)]]
b = ((0,0), (1,0), (2,2))

def chi(x, v):
    return root(sum(r*s for r,s in zip(x,v)))

def spectrum(L):
    return [tuple((v-j*a) % 3 for v,a in zip(b[j],L)) for j in vals]

def sample(a, L, t):
    return [add(mul(coeff[a][j], characters[j][x])
                for j,v in enumerate(spectrum(L)) if v == t) for x in vals]

for j in vals:
    for k in vals:
        assert inner(characters[j], characters[k]) == scale(3*(j == k), I)
for L in E:
    slots = spectrum(L)
    for j in vals:
        for x in E:
            # Fourier transport V_x and the translated address.
            assert mul(conj(chi(x,b[j])), chi(x,tuple(j*a for a in L))) == conj(chi(x,slots[j]))
    for t in E:
        for a,c in product(range(2), repeat=2):
            f,g = sample(a, L,t),sample(c,L,t)
            M = project(outer(f,g))
            for j in vals:
                assert apply(M, characters[j]) == [
                    scale(3*(slots[j]==t), mul(mul(coeff[a][j],conj(coeff[c][j])),z))
                    for z in characters[j]]
            if a==c:
                for u in E:
                    if u!=t:
                        assert apply(M, sample(0,L,u)) == [Z]*3
                        assert apply(M, sample(1,L,u)) == [Z]*3
        for j in vals:
            # Indicator Fourier inversion. No factor q remains in reconstructed g.
            assert add(mul(chi(x,t),conj(chi(x,slots[j]))) for x in E)==scale(len(E)*(slots[j]==t),I)
for a,j in product(range(2), vals):
    for L in E:
        assert add(inner(sample(a,L,t),characters[j]) for t in E)==scale(3, coeff[a][j])
# Projection picking out the j-th line by a generator of B.
for j,k in product(vals,repeat=2):
    assert add(mul(chi((1,0),spectrum(L)[j]),conj(chi((1,0),spectrum(L)[k])))
               for L in E)==scale(len(E)*(j==k),I)
bad_sign=sum(chi(x,spectrum(L)[j])!=conj(chi(x,spectrum(L)[j])) for x,L,j in product(E,E,vals))
assert bad_sign>0
# Averaging a PSD kernel on a grading-incompatible partition can fail positivity.
# On 3 points identify diagonal entries 0,1 only. The partition is closed
# under transpose but multiplying kernel operators need not preserve it.
M = outer([(1,0),(0,0),(1,0)],[(1,0),(0,0),(1,0)])
bad = [[scale(2,z) for z in row] for row in M]
bad[0][0]=bad[1][1]=I
v=[I,Z,(-1,0)]
assert inner(apply(M,v),v)==Z and inner(apply(bad,v),v)==(-1,0)
print("HC-X1.1",len(E)**2*4,"matrix pairs,",len(E)**3*3,"inverse Fourier summands")
print("HC-X1.2 wrong Fourier sign",bad_sign,"of",len(E)**2*3)
print("HC-X1.3 arbitrary symmetric kernel partition negative form (scaled)",inner(apply(bad,v),v))

