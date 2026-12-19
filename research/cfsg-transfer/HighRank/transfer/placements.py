"""Integral column placement and exact linear algebra for the two centralizers.
Independent of character tables, numerical libraries and lattice search software.
All indices in the placement routine run from zero.
"""
from fractions import Fraction as Q
from math import isqrt, gcd


def require(ok, label):
    if not ok:
        raise ValueError(label)


def reject(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise ValueError("negative control was accepted")


def integral(v):
    require(all(x==int(x) for x in v), "expected integers")
    return [int(x) for x in v]


def tr(A):
    return [list(v) for v in zip(*A,strict=True)]


def dot(u,v):
    return sum(x*y for x,y in zip(u,v,strict=True))


def mul(A,B):
    C = tr(B)
    return [[dot(r,c) for c in C] for r in A]


def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def reduce_matrix(rows,width):
    # Eliminate in the first width columns, carrying any others along.
    a = [list(map(Q,r)) for r in rows]
    rank = 0
    pivots = []
    det = Q(1)
    for j in range(width):
        p = next((i for i in range(rank,len(a)) if a[i][j]),None)
        if p is None:
            continue
        if p!=rank:
            a[rank],a[p] = a[p],a[rank]
            det = -det
        t = a[rank][j]
        det *= t
        a[rank] = [x/t for x in a[rank]]
        for i in range(len(a)):
            t = a[i][j]
            if t and i!=rank:
                a[i] = [x-t*y for x,y in zip(a[i],a[rank],strict=True)]
        pivots.append(j)
        rank += 1
    return a,pivots,det if rank==width==len(a) else Q(0)


def null(rows):
    # Return a matrix with columns a rational basis for the nullspace.
    n = len(rows[0])
    a,pivots,_ = reduce_matrix(rows,n)
    free = [j for j in range(n) if j not in pivots]
    B = [[Q(0)]*len(free) for _ in range(n)]
    for i,j in enumerate(free):
        B[j][i] = Q(1)
        for k,r in enumerate(pivots):
            B[r][i] = -a[k][j]
    require(all(not any(r) for r in mul(rows,B)), "kernel")
    return B


def inverse(B):
    n = len(B)
    a,pivots,det = reduce_matrix([list(r)+u for r,u in zip(B,eye(n))],n)
    require(len(pivots)==n, "singular basis")
    return [r[n:] for r in a],det


def congruence_index(n,conditions):
    # rows of Z generate the current solution lattice modulo the lcm.
    # Only residues are needed in order to evaluate later conditions.
    modulus = 1
    for m,w in conditions:
        require(m>0 and len(w)==n, "condition")
        modulus = modulus*m//gcd(m,modulus)
    Z = eye(n)
    index = 1
    for m,w in conditions:
        values = [dot(row,w)%m for row in Z]
        # Integer Euclidean steps on pairs of generators. All but one
        # value are cleared before reducing its order in Z/mZ.
        for j in range(1,n):
            while values[j]:
                q = values[0]//values[j]
                values[0],values[j] = values[j],values[0]-q*values[j]
                Z[0],Z[j] = Z[j],[(x-q*y)%modulus for x,y in zip(Z[0],Z[j])]
        cost = m//gcd(m,values[0])
        index *= cost
        Z[0] = [cost*x%modulus for x in Z[0]]
    return index


def check_basis(raw,F,principal,conditions):
    n = len(principal)
    require(len(raw)==n and all(len(row)==n+1 and row[0]>0 for row in raw),"basis size")
    V = [[Q(x,m) for x in r] for m,*r in raw]
    inv,det = inverse(V)
    U = [integral(row) for row in inv]
    require(mul(U,V)==eye(n),"inverse")
    index = congruence_index(n,conditions)
    require(abs(det)*index==1,"lattice index")
    for row in tr(U):
        require(all(dot(row,w)%m==0 for m,w in conditions),"congruences")
    gram = [integral(r) for r in mul(mul(V,F),tr(V))]
    first = integral([dot(r,principal) for r in V])
    return gram,first,U,index


def canon(rows):
    # Keep the first coordinate marked. Ignore zero coordinates on the
    # current prefix and quotient out signed permutations of the others.
    tail = []
    for v in rows[1:]:
        a = next((x for x in v if x),0)
        if a:
            tail.append(tuple(v) if a>0 else tuple(-x for x in v))
    return (tuple(rows[0]), *sorted(tail,reverse=True))


def extend(old,gram,first,k,target):
    """Try every placement of column k, preserving preceding scalar products."""
    m = len(old)
    budget = gram[k][k]-first[k]**2
    require(budget>=0,"principal too long")
    goal = [gram[k][j]-first[k]*first[j] for j in range(k)]
    remaining = [gram[j][j]-first[j]**2 for j in range(k)]
    support = [[j for j,x in enumerate(r) if x] for r in old]
    unused = list(range(1,m))
    schedule = []
    while unused:
        # Prefer a forced step, otherwise a short unfilled support.
        # This ordering affects only the running time.
        def score(i):
            sizes = [remaining[j]-old[i][j]**2 for j in support[i]]
            return (0 in sizes, sum(1000000//(s*s) for s in sizes if s))
        i = max(unused,key=score)
        unused.remove(i)
        forced = None
        for j in support[i]:
            remaining[j] -= old[i][j]**2
            if not remaining[j]:
                forced = j
        schedule.append((i,forced,remaining[:]))
    require(not any(remaining), "old norms")

    a = [first[k]]+[0]*(m-1)

    def tail(h,limit,added):
        if h==0:
            rows = [r+(x,) for r,x in zip(old,a,strict=True)]
            rows += [(0,)*k+(v,) for v in added]
            target.add(canon(rows))
            return
        for v in range(1,min(limit,isqrt(h))+1):
            tail(h-v*v,v,added+(v,))

    def visit(s,h):
        if s==len(schedule):
            if not any(goal):
                tail(h,isqrt(h),())
            return
        i,j,r = schedule[s]
        if j is not None:
            if goal[j]%old[i][j]:
                return
            candidates = (goal[j]//old[i][j],)
        else:
            candidates = range(-isqrt(h),isqrt(h)+1)
        for v in candidates:
            left = h-v*v
            if left<0:
                continue
            if any((goal[l]-v*old[i][l])**2 > left*r[l] for l in support[i]):
                continue
            for l in support[i]:
                goal[l] -= v*old[i][l]
            a[i] = v
            visit(s+1,left)
            for l in support[i]:
                goal[l] += v*old[i][l]

    visit(0,budget)


def placements(G,first,order):
    require(sorted(order)==list(range(len(G))), "order")
    gram = [[G[i][j] for j in order] for i in order]
    marked = [first[i] for i in order]
    S = {((),)}
    sizes = [1]
    for k in range(len(order)):
        new = set()
        for old in S:
            extend(old,gram,marked,k,new)
        S = new
        sizes.append(len(S))
    answers = []
    inverse_order = [order.index(j) for j in range(len(order))]
    for rows in sorted(S):
        M = [[v[i] for i in inverse_order] for v in rows]
        require(M[0]==first and mul(tr(M),M)==G, "Gram replay")
        answers.append(M)
    return sizes, answers
