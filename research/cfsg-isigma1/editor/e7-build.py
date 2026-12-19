"""Produce integer matrices for the tangent intertwiner used for adjoint E7.
This is a generator. e7-check.py verifies the result independently of the path choices."""
from collections import defaultdict
from exceptional import add, cartan, check, closure, unit
import json

C = cartan("E7")
S = [unit(7, i) for i in range(7)]


def dot(a, b):
    return sum(x*y for x,y in zip(a,b))


roots = closure(S, lambda a: [add(a, e, -dot(a, row)) for row,e in zip(C,S)], 126)
labels = list(range(7)) + roots
n = len(labels)
index = {v:i for i,v in enumerate(labels)}


def compose(A,B):
    R = defaultdict(int)
    column = defaultdict(list)
    for (i,k),v in A.items():
        column[k].append((i,v))
    for (k,j),w in B.items():
        for i,v in column[k]:
            R[i,j] += v*w
    return R


def comm(A,B):
    R = compose(A,B)
    for key,z in compose(B,A).items():
        R[key] -= z
    return {key:z for key,z in R.items() if z}


def letter(i, sign):
    a = tuple(sign*z for z in S[i])
    L = {(index[a], j):abs(C[j][i]) for j in range(7) if C[j][i]}
    for r in roots:
        v = add(r,a)
        if v in index:
            L[index[v],index[r]] = 1
        if not any(v):
            L[i,index[r]] = 1
    return L


generators = {(i,s):letter(i,s) for s in (-1,1) for i in range(7)}
sgn = {0:1}
for i in range(7):
    for j in list(sgn):
        for h in range(7):
            if C[j][h] == -1:
                sgn[h] = -sgn[j]
D = {}
for i in range(7):
    D[i] = {(index[v],index[v]):-sgn[i]*dot(C[i],v) for v in roots if dot(C[i],v)}
for a in sorted(roots,key=lambda v:sum(map(abs,v))):
    s = 1 if sum(a)>0 else -1
    for i,u in enumerate(S):
        if a == tuple(s*x for x in u):
            D[a] = {k:s*sgn[i]*x for k,x in generators[i,s].items()}
            break
        b = add(a,u,-s)
        if b in D:
            D[a] = comm(generators[i,s],D[b])
            break
    check(a in D, "predecessor")
print('{"roots":'+json.dumps(roots,separators=(',',':'))+',"matrices":[')
for j,label in enumerate(labels):
    data = sorted([i,h,v] for (i,h),v in D[label].items())
    print(json.dumps(data,separators=(',',':')) + (',' if j+1<n else ']}'))
