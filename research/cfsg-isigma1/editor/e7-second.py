"""Reconstruction of the auxiliary tests in local/e7-review.md, CL-E.
The first part uses a norm box and infinitesimal bracket identities instead
of the orbit and polynomial routines in e7-check.py. The last part exercises
that checker on controls, including a harmless normalization change."""
from collections import Counter
from itertools import product
from math import isqrt
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
data = json.loads((HERE/'e7.json').read_text())
roots = list(map(tuple, data['roots']))
ops = data['matrices']
edges = [(0,2),(1,3),(2,3),(3,4),(4,5),(5,6)]
I = range(7)
J = range(133)
C = [[2 if i == j else -int(tuple(sorted((i,j))) in edges)
      for j in I] for i in I]
def need(t, label):
    if not t:
        raise ValueError(label)

def det(A):
    # Laplace expansion, dropping zero terms.
    if not A:
        return 1
    return sum((-1)**j * a * det([r[:j]+r[j+1:] for r in A[1:]])
               for j,a in enumerate(A[0]) if a)

leading = [det([r[:k] for r in C[:k]]) for k in range(1,8)]
cofactors = [det([r[:i]+r[i+1:] for j,r in enumerate(C) if i != j]) for i in I]
need(leading == [2,4,6,5,4,3,2] and cofactors == [4,7,12,24,15,8,3], "minors")
bounds = [isqrt(2*t//leading[-1]) for t in cofactors]
points, norm_roots = 0, set()
for v in product(*(range(-b, b+1) for b in bounds)):
    points += 1
    if sum(x*x for x in v)-sum(v[i]*v[j] for i,j in edges)==1:
        norm_roots.add(v)
need(points==165375 and len(roots)==len(norm_roots)==126 and
     norm_roots==set(roots) and max(abs(sum(v)) for v in roots)==17, "box")
print("minors",leading,"diagonal cofactors",cofactors)
print("box",bounds,"tuples",points,"roots",len(roots),"maximum absolute height",17)

def shift(v,i,t):
    return v[:i]+(v[i]+t,)+v[i+1:]
def simple(i,s=1):
    return shift((0,)*7,i,s)
def clean(v):
    return {i:t for i,t in v.items() if t}
def combine(terms):
    z = Counter()
    for t,v in terms:
        for i,u in v.items():
            z[i] += t*u
    return clean(z)

index = {v:i+7 for i,v in enumerate(roots)}
br = [[{} for _ in J] for _ in J]
for a,rows in enumerate(ops):
    for c,b,w in rows:
        need(c not in br[a][b] and w!=0, "sparse term")
        br[a][b][c] = w
nonempty = sum(bool(v) for row in br for v in row)
terms = sum(len(v) for row in br for v in row)
need((nonempty,terms)==(5082,5544), "bracket size")
need(all(not combine([(1,br[i][j]),(1,br[j][i])]) for i,j in product(J,repeat=2)), "skew")
print("skew bracket, occupied pairs",nonempty,"terms",terms)
hist = Counter()
growing = derivations = 0
eps = [1,-1,-1,1,-1,1,-1]
for i,s in product(I,[1,-1]):
    a = index[simple(i,s)]
    A = [{a:abs(C[j][i])} if C[j][i] else {} for j in I]
    for v in roots:
        if v==simple(i,-s):
            A.append({i:1})
        elif v==simple(i,s):
            A.append({})
        else:
            offsets = tuple(t for t in range(-2*bounds[i],2*bounds[i]+1)
                            if shift(v,i,t) in norm_roots)
            if s==1:
                hist[offsets] += 1
            w = shift(v,i,s)
            A.append({index[w]:1} if w in norm_roots else {})
            if w in norm_roots and abs(sum(w))>abs(sum(v)):
                need(offsets==tuple(sorted((0,s))), "growth")
                growing += 1
    for b in J:
        need(br[a][b]==combine([(s*eps[i],A[b])]),"derivative signs")
    for b,c in product(J,repeat=2):
        left = combine((t,A[j]) for j,t in br[b][c].items())
        right = combine([(t,br[j][c]) for j,t in A[b].items()] +
                        [(t,br[b][j]) for j,t in A[c].items()])
        need(left==right,"derivation")
        derivations += 1
need(hist==Counter({(-1,0):224,(0,):420,(0,1):224}) and growing==224, "offsets")
need(derivations==247646, "derivation count")
need(all(not any(t%2 for t in combine((1,br[j][b]) for j in [1,4,6]).values()) for b in J),
     "characteristic two")
print("offsets",sorted(hist.items()),"absolute height increases",growing)
print("derivations",derivations,"D(h1+h4+h6) zero in characteristic 2")

# Deliberately reuse the main verifier only for its robustness tests.
spec = importlib.util.spec_from_file_location("reader", HERE/'e7-check.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
def fails(prefix, f, *args):
    try:
        f(*args)
    except ValueError as err:
        if str(err).startswith(prefix):
            return
        raise
    raise ValueError("missing rejection: "+prefix)

w = shift(simple(0),2,1)
bad = roots.copy()
bad[roots.index(w)] = simple(0,2)
fails("missing reflection",m.verify_roots,bad)
D = m.matrices(ops)
flipped = [m.times(d,-1) for d in D]
for i,s in product(I, [1,-1]):
    m.check_action(flipped,m.letter(i,s,index))
X,Y = [m.letter(0,s,index) for s in [1,-1]]
badD = D.copy()
badD[index[w]] = flipped[index[w]]
fails("equivariance",m.check_action,badD,X)
badX = X.copy()
badX[index[simple(0)],index[simple(0,-1)],2] *= -1
fails("divided powers",m.series,badX)
for U,s in [(X,1),(Y,-1)]:
    U[index[simple(0,s)],2,1] *= -1
    m.series(U)
    fails("equivariance",m.check_action,D,U)
m.check_torus(X,Y,0,[(0,)*7]*7+roots)
print("rejected replacement root, local D sign, quadratic sign and two Cartan-column signs")
print("global D sign change accepted for all 14 letters")
