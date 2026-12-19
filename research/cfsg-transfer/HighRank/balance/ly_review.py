"""Independent checks for FortyTwo and the 42-coordinate computation.

Run with Python 3.11 or newer. The optional argument is the directory
containing ly.py, ly-basis.json and ly.txt. No code there is imported.
All uses of ly.txt below check the output, not the search or its bounds.
"""
from collections import Counter
from fractions import Fraction as Q
from math import factorial, isqrt, prod
from pathlib import Path
import ast
import json
import sys

ORDER = [i-1 for i in (1,9,10,2,3,4,5,6,7,11,12,13,8,14,15,16,19,17,32,
                       18,20,21,22,27,23,24,26,29,30,25,28,31,33,34,35,36,37,38,39,40,41,42)]
H = factorial(11)
PAIRS = {"11":(-11,-1), "22":(-11,-1), "33":(-11,-1), "21":(21,1),
         "42":(21,1), "40":(40,0), "24B":(24,0)}
EVEN = {
    "2":(), "4":(2,2), "6A":(3,), "6B":(3,3), "6C":(3,3,3),
    "8A":(4,2), "8B":(4,2,2,2), "10A":(5,), "10B":(5,5),
    "12A":(3,2,2), "12B":(3,3,2,2), "14":(7,), "18":(9,),
    "20":(5,2,2), "22":(11,), "24A":(4,2,3), "24B":(4,6),
    "28":(7,2,2), "30A":(5,3), "30B":(5,3,3), "40":(4,2,5), "42":(7,3),
}


def check(ok):
    if not ok:
        raise ValueError("failed check")


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def solve(equations, n):
    # Linear equations with the affine constant last. Return the general
    # solution coordinate by coordinate with the affine constant FIRST.
    basis = {}
    for row in equations:
        a = list(map(Q, row))
        check(len(a) == n+1)
        for j, b in basis.items():
            if a[j]:
                w = a[j]
                a = [x-w*y for x, y in zip(a, b)]
        j = next((i for i in range(n) if a[i]), None)
        if j is None:
            if a[-1]:
                return None
            continue
        w = a[j]
        a = [x/w for x in a]
        for i, b in basis.items():
            if b[j]:
                basis[i] = [y-b[j]*x for x, y in zip(a, b)]
        basis[j] = a
    free = [j for j in range(n) if j not in basis]
    return [([-basis[i][-1]]+[-basis[i][j] for j in free] if i in basis else
             [Q(0)]+[Q(i == j) for j in free]) for i in range(n)]


def involutions(a, budget, perm):
    if not budget:
        yield tuple(perm)
        return
    if len(a) > 2*budget:
        yield from involutions(a[1:], budget, perm)
    for i in range(1, len(a)):
        u, v = a[0], a[i]
        perm[u], perm[v] = v, u
        yield from involutions(a[1:i]+a[i+1:], budget-1, perm)
        perm[u], perm[v] = u, v


def counts(local):
    f = set(involutions(list(range(11)), 4, list(range(11))))
    check(len(f) == 17325)
    records = {k:(c, n) for k, c, n in local}
    for k, lenses in EVEN.items():
        w = []
        for length in lenses+(1,)*(11-sum(lenses)):
            i = len(w)
            w += list(range(i+1, i+length))+[i]
        count = 2*sum(tuple(v[i] for i in w) in f for v in f)
        size = factorial(11-sum(lenses))*prod(j**m*factorial(m)
                                               for j, m in Counter(lenses).items())
        if k in ("22","42"):
            size *= 2
        if any(j%2 == 0 for j in lenses) and k not in ("24B","40"):
            size //= 2
        check(records[k] == (size, count))
    check(sum(1+(k in PAIRS) for k in EVEN) == 26)


def geometry(local, M):
    n = len(local)
    check(n == len(M) == 42 and sorted(ORDER) == list(range(n)))
    F = [[0]*n for _ in range(n)]
    for j, (k,c,v) in enumerate(local):
        if k.endswith("'"):
            check(k[:-1] in PAIRS and local[j-1][:2] == (k[:-1],c) and not v)
        elif k in PAIRS:
            d, s = PAIRS[k]
            y = Q(2*c,abs(d))
            F[j][j] = y*(abs(d)+s*s)/4
            F[j+1][j] = F[j][j+1] = -s*y/2
            F[j+1][j+1] = y
        else:
            F[j][j] = c
    V = [[Q(x,M[i][0]) for x in M[i][1:]] for i in ORDER]
    first = [dot(r,[int(not k.endswith("'")) for k,_,_ in local]) for r in V]
    C = [H*H*dot(r,[w for _,_,w in local]) for r in V]
    W = solve([list(x)+[-int(i==0)] for i,x in enumerate(zip(*V))],n)
    check(W is not None and all(len(r)==1 for r in W))
    Fv = [[dot(r,u) for r in F] for u in V]
    R = [[dot(r,v)-a*b for r,a in zip(Fv,first)] for v,b in zip(V,first)]
    check(all(x == int(x) for r in R+[first] for x in r))
    return F,V,first,C,[r[0] for r in W],[list(map(int,r)) for r in R]

def partitions(cost, least=1):
    if cost == 0:
        yield ()
    for v in range(least, isqrt(cost)+1):
        for tail in partitions(cost-v*v, v):
            yield (v,)+tail


def grow(Gram, k, X):
    # Rows sorted, with first nonzero entry positive. The principal
    # coordinate is suppressed. Process short supports before long ones.
    m = len(X)
    goal = Gram[k][:k]
    support = [{a for a,r in enumerate(X) if r[j]} for j in range(k)]
    A = [Gram[j][j] for j in range(k)]
    path = []
    for _ in range(m):
        j = min((j for j in range(k) if support[j]),key=lambda j:(len(support[j]),A[j],j))
        a = min(support[j],key=lambda a:(-abs(X[a][j]),a))
        force = len(support[j]) == 1
        r = X[a]
        active = []
        for h,x in enumerate(r):
            if x:
                support[h].remove(a)
                A[h] -= x*x
                active.append((h,x,A[h]))
        path.append((a,j,force,a>0 and X[a-1]==r,active))
    check(A == [0]*k)
    y = [None]*m

    def place(i, budget):
        if i == m:
            if not any(goal):
                old = tuple(r+(u,) for r,u in zip(X,y))
                for t in partitions(budget):
                    yield tuple((0,)*k+(u,) for u in t)+old
            return
        a,j,force,same,active = path[i]
        up = isqrt(budget)
        lo = y[a-1] if same else -up
        if force:
            u,h = divmod(goal[j],X[a][j])
            if h or u<lo or u*u>budget:
                return
            candidates = (u,)
        else:
            candidates = range(max(-up,lo),up+1)
        for u in candidates:
            cost = budget-u*u
            if any((goal[h]-x*u)**2 > q*cost for h,x,q in active):
                continue
            y[a] = u
            for h,x,_ in active:
                goal[h] -= x*u
            yield from place(i+1,cost)
            for h,x,_ in active:
                goal[h] += x*u
            y[a] = None

    yield from place(0,Gram[k][k])


def quad(a, b):
    u,x,y = a
    v,r,s = b
    return [u*r+v*x, u*s+v*y, x*r, x*s+y*r, y*s, u*v]


def assess(X, first, C, W):
    B = [first]+list(X)
    t = [dot(r,W) for r in B]
    I = [i for i,x in enumerate(t) if x]
    check(len(I)==43 and t[0]==1)
    columns = list(zip(*B))
    # Unknowns are lambda_i = |G| t_i^2 / d_i.
    L = solve([[u[i] for i in I]+[-v] for u,v in zip(columns,C)],len(I))
    check(all(len(x)==3 for x in L))
    L = dict(zip(I,L))
    eq = []
    for c in columns:
        J = [i for i,x in enumerate(c) if x]
        if len(J)==3 and all(i in L for i in J):
            a = [0]*6
            for i in J:
                r = quad(*(L[j] for j in J if j!=i))
                a = [x+c[i]*t[i]**2*y for x,y in zip(a,r)]
            eq.append(a)
    check(len(eq)==15)
    forms = solve(eq,5)
    if forms is None:
        return "inconsistent quadratics",None
    (a,*x),(b,*y) = forms[:2]
    fixed = {i:u+v*a+w*b for i,(u,v,w) in L.items() if all(v*r+w*s==0 for r,s in zip(x,y))}
    N = fixed[0]
    check(N>0 and N==int(N))

    def valid(z):
        return z!=0 and z==int(z) and N%int(z)==0

    degree = {i:t[i]**2*N/u for i,u in fixed.items()}
    if not all(valid(v) for v in degree.values()):
        return "impossible ratio",None
    n = len(t)
    eq = [list(u)+[0] for u in columns]+[[int(i==j) for j in range(n)]+[-z] for i,z in degree.items()]
    A = solve(eq,n)
    check(A is not None)
    # Add orthogonality to all homogeneous degree solutions.
    Z = solve(eq+[list(r)+[0] for r in list(zip(*A))[1:]],n)
    check(all(len(r)==1 for r in Z))
    z = [r[0] for r in Z]
    slack = dot(z,z)-N
    check(slack>=0)
    if slack:
        return "excess "+str(slack),None
    if not all(valid(v) for v in z):
        return "nondivisor",None
    return "retained",(N,z,B)

def verify(local, F, V, solution, report):
    N, z, B = solution
    rows = sorted([abs(d)]+[v if d>0 else -v for v in row] for d,row in zip(z,B))
    got = sorted([r[0]]+[dot(v,r[1:]) for v in V] for r in report)
    check(got == rows and len(rows)==53 and sum(r[0]**2 for r in report)==N)
    d,*A = zip(*report)
    for i,col in enumerate(A):
        check(dot(d,col)==0 and [dot(col,r) for r in A]==F[i])
        check(sum(Q(int(N)*t*t*x,H*H*deg) for t,x,deg in zip(A[0],col,d))==local[i][2])
    check(Q(1,H)+sum(Q(n,c) for _,c,n in local)+
          sum(Q(n,c) for k,c,n in local if k in PAIRS)==N/(H*H)-10)


def main(folder):
    source = (folder/"ly.py").read_text(encoding="utf8")
    local = ast.literal_eval(source.split("LOCAL = ")[1].split("NAMES")[0])
    M = json.loads((folder/"ly-basis.json").read_text(encoding="utf8"))
    counts(local)
    F,V,first,C,W,R = geometry(local,M)
    stage = {()}
    labels = []
    for k in range(len(R)):
        stage = {Y for X in stage for Y in grow(R,k,X)}
        labels.append(len(stage))
    print("nonempty prefixes",*labels)
    decisions = [assess(X,first,C,W) for X in stage]
    print("dispositions",sorted(Counter(k for k,_ in decisions).items()))
    solution, = [u for k,u in decisions if k=="retained"]
    print("order",solution[0],"rows",len(solution[1]))
    lines = (folder/"ly.txt").read_text(encoding="utf8").strip().splitlines()
    check(lines[-54].split()[1:]==[k for k,_,_ in local])
    report = [list(map(int,line.split())) for line in lines[-53:]]
    verify(local,F,V,solution,report)
    bad = [r[:] for r in report]
    bad[2][1] += 1
    for target, args in [(verify,(local,F,V,solution,bad)),
                         (verify,(local,F,V,solution,report[:-1])),
                         (counts,([("2",H,0)]+local[1:],))]:
        try:
            target(*args)
        except ValueError:
            continue
        raise ValueError("accepted a negative control")
    print("flip and character checks passed, negative controls 3")


if __name__ == "__main__":
    folder = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"transfer"
    main(folder)
