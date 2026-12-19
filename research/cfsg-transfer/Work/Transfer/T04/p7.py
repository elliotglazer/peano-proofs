"""Replay of G23/P7 finite character tables, as described in T04.md.
Supply a pinned AxiomMath/CFSG checkout, or pipe the same arrays as JSON.
This reads literal tables only. No Lean code is run.
"""
from ast import literal_eval
from itertools import product
from pathlib import Path
import json
import re
import sys


def tables(root):
    d = root/'Certificates/Data'
    p = root/'CFSG/GH74/QTGen4/Recog/G23/P7'
    paths = {
        d/'G23RecogGlueInputs.lean': ('fwdTab','bwdTab'),
        d/'G23RecogHCharInputs.lean': ('hcSize','hcOrd','hcDfl','hcWords','hcI','hcA','hcCt'),
        p/'Leaf/HCharTableTab.lean': ('hcT','hcQ','hcDcl'),
        p/'OpenLeaves.lean': ('psiTerms','psiGram','charDegs'),
    }
    result = {}
    for path, names in paths.items():
        data = path.read_text('utf8')
        for name in names:
            row = data.split('def '+name+' :',1)[1].split(':=',1)[1].split('\n\n',1)[0]
            row = row.replace('!', '').replace('true', '1').replace('false', '0')
            assert re.fullmatch(r'[\s\[\](),0-9-]+', row)
            result[name] = literal_eval(row.strip())
    return result


def mul(a,b):
    return tuple(a[k] for k in b)


def inv(a):
    return tuple(a.index(k) for k in range(32))


def power(a,n):
    b = I
    for j in range(n):
        b = mul(b,a)
    return b


def order(a):
    b = I
    for n in range(1,577):
        b = mul(b,a)
        if b == I:
            return n
    raise ValueError("bad element")


def evaluate(word):
    b = I
    for k,e in word:
        b = mul(b, F[k] if e else R[k])
    return b


if __name__ == '__main__':
    A = tables(Path(sys.argv[1])) if len(sys.argv) > 1 else json.load(sys.stdin)
    I = tuple(range(32))
    F,R = ([tuple(r) for r in A[t]] for t in ('fwdTab','bwdTab'))
    assert len(F) == len(R) == 5 and all(inv(x) == y for x,y in zip(F,R))
    z = power(mul(F[0],F[1]),2)
    H = {I}
    queue = [I]
    for x in queue:
        for g in F:
            y = mul(x,g)
            if y not in H:
                H.add(y)
                queue.append(y)
                assert len(H) <= 576
    assert len(H) == 576
    reps = list(map(evaluate,A['hcWords']))
    assert reps[:2] == [I,z] and len(reps) == 20
    N = range(20)
    cls = [{mul(mul(h,x),inv(h)) for h in H} for x in reps]
    c = list(map(len,cls))
    assert sum(c) == 576 and c == A['hcSize'] and set.union(*cls) == H
    index = {x:i for i in N for x in cls[i]}
    ords = list(map(order,reps))
    D = [j for j in N if ords[j] == 3 or
         (ords[j]%2 == 0 and power(reps[j],ords[j]//2) == z)]
    assert ords == A['hcOrd'] and [j in D for j in N] == A['hcDfl']
    assert D == A['hcDcl'] and len(D) == 15
    invols = [h for h in H if h != I and mul(h,h) == I]
    counts = [sum(h != z if x == z else mul(h,x) == mul(inv(x),h)
                  for h in invols) for x in reps]
    assert counts == A['hcCt']
    for a,i in enumerate(A['hcI']):
        for k,x in enumerate(reps):
            vals = [0]*20
            for y in cls[i]:
                vals[index[mul(inv(y),x)]] += 1
            assert vals == [A['hcA'][a][j][k] for j in N]
    T = A['hcT']
    deg = [row[0] for row in T]
    assert min(deg) > 0 and deg == A['charDegs'] and T[0] == [1]*20
    def dot(x,y):
        return sum(c[j]*x[j]*y[j] for j in N)
    for i,j in product(N,repeat=2):
        assert dot(T[i],T[j]) == 576*(i == j)
        if i != j:
            assert any(deg[j]*T[i][k] != deg[i]*T[j][k] for k in A['hcI'])
        for a,r in enumerate(A['hcI']):
            assert deg[i]*dot(T[i],A['hcA'][a][j]) == c[r]*T[i][r]*c[j]*T[i][j]
    M = range(15)
    Psi = [[sum(s*T[i][j] for i,s in terms) for j in N] for terms in A['psiTerms']]
    for i,j in product(M,repeat=2):
        assert dot(Psi[i],Psi[j]) == 576*A['psiGram'][i][j]
        assert sum(A['hcQ'][i][k]*Psi[k][D[j]] for k in M) == 576*(i == j)
    for i in M:
        assert all(j in D or Psi[i][j] == 0 for j in N)
        assert dot(Psi[i],T[0]) == 576*(i in (0,10))
        assert dot(Psi[i],T[8]) == -576*(i == 0)
    assert T[8][1] == 9 and T[19][1] == -8
    assert all(ords[j] != 4 or T[8][j] == -3 for j in D)
    assert sum(c[j]*T[8][j] for j in D) == -171
    assert sum(c[j] for j in D) == 413 and len(invols)-1 == 90
    assert sum(c[j] for j in N if ords[j] == 4 and j not in D) == 72
    assert sum(c[j]*Psi[0][j]*counts[j] for j in D) == 7200
    print("H",len(H),"classes",len(c),"products",4*20*20,"involutions",len(invols))
    print("support",D,"rows and section data verified")
