"""Generate the seven fixed-rank TauCeti root-chart tables from Dynkin data.
Optional cross-check of literal weight/permutation lists at the reading revision."""
import argparse
from collections import deque
from hashlib import sha256
from math import factorial
from pathlib import Path
import re

PIN = "8da081f38942c3b2b4930ac863f772106d6ef9d8"
def check(ok, why):
    if not ok:
        raise ValueError(why)


def cartan(tag):
    n = int(tag[-1])
    edges = {
        "D4": [(0,2),(1,2),(2,3)],
        "F4": [(0,1),(1,2),(2,3)],
        "G2": [(0,1)],
    }.get(tag, [(0,2),(1,3)] + [(i,i+1) for i in range(2,n-1)])
    C = [[2*int(i == j) for j in range(n)] for i in range(n)]
    for i,j in edges:
        C[i][j]=C[j][i]=-1
    if tag == "F4":
        C[1][2] = -2
    if tag == "G2":
        C[1][0] = -3
    return C


def unit(n,j):
    return tuple(int(i==j) for i in range(n))


def add(x,y,c=1):
    return tuple(a+c*b for a,b in zip(x,y))


def closure(seed, reflections, limit):
    pending = deque(seed)
    seen = set(seed)
    while pending:
        x = pending.popleft()
        for y in reflections(x):
            if y not in seen:
                seen.add(y)
                check(len(seen) <= limit, "orbit bound")
                pending.append(y)
    check(len(seen) == limit, "orbit size")
    return sorted(seen)


def moved(w, perm):
    return tuple(w[perm.index(j)] for j in range(len(perm)))


def minuscule(tag):
    typ = tag[-2:]
    C = cartan(typ)
    n = len(C)
    start = {"D4":[3,1,0], "E6":[0], "E7":[6]}[typ]
    nweights = {"D4":24, "E6":27, "E7":56}[typ]
    weights = closure([unit(n,j) for j in start],
                      lambda x: [add(x,C[i],-x[i]) for i in range(n)], nweights)
    sign = {w:1 for w in weights}
    if tag == "2E6":
        sign.update({tuple(-v for v in w):-1 for w in weights})
        weights=sorted(sign)
        check(len(weights)==54,"dual overlap")
    check(all(abs(i)<=1 for w in weights for i in w),"minuscule")
    ops = {}
    for i in range(n):
        for s in (1,-1):
            ops[i,s] = {(weights.index(add(w,C[i],s)),j):sign[w]
                        for j,w in enumerate(weights) if w[i] == -s}
    aut, scales = list(range(len(weights))), [1]*len(weights)
    sigma = list(range(n))
    if tag in ("2E6","3D4"):
        sigma = [5,1,4,3,2,0] if tag=="2E6" else [3,0,2,1]
        aut = [weights.index(moved(w,sigma)) for w in weights]
        scales = [(-1 if sum(w[1:5])%2 else 1) for w in weights] if tag=="2E6" else scales
        if tag=="2E6":
            check(any({(aut[x],aut[y]):v for (x,y),v in op.items()} != ops[sigma[i],s]
                      for (i,s),op in ops.items()), "unsigned control")
        if tag=="3D4":
            check(aut != [aut.index(j) for j in range(24)], "reversed triality control")
        for (i,s),op in ops.items():
            actual = {(aut[x],aut[y]):v*scales[x]*scales[y] for (x,y),v in op.items()}
            check(actual==ops[sigma[i],s],"diagram")
        for a in range(len(weights)):
            b, coef = a,1
            for _ in range(int(tag[0])):
                coef *= scales[b]
                b = aut[b]
            check((b,coef)==(a,1),"order")
    return weights, ops, aut, scales


def geck(tag):
    C = cartan(tag)
    n = len(C)
    size = {"G2":12, "F4":48, "E8":240}[tag]
    simples = [unit(n,j) for j in range(n)]
    def weight(x):
        return tuple(sum(x[k]*C[k][j] for k in range(n)) for j in range(n))
    roots = closure(simples,lambda x: [add(x,a,-u) for a,u in zip(simples,weight(x))],size)
    ix = {x:n+i for i,x in enumerate(roots)}
    weights = [(0,)*n]*n + [weight(x) for x in roots]
    ops = {}
    for i,alpha in enumerate(simples):
        for s in (1,-1):
            beta = tuple(s*x for x in alpha)
            A = {(ix[beta],j):abs(C[i][j]) for j in range(n) if C[i][j]}
            A[i,ix[tuple(-x for x in beta)]] = 1
            for x in roots:
                y=add(x,beta)
                if y in ix:
                    count=1
                    while add(x,beta,-count) in ix:
                        count+=1
                        check(count <= size,"string")
                    A[ix[y],ix[x]] = count
            ops[i,s] = A
    return weights, ops, list(range(n+size)), [1]*(n+size)


def mul(A,B):
    out={}
    for (i,j),x in A.items():
        for (l,k),y in B.items():
            if j==l:
                out[i,k] = out.get((i,k),0)+x*y
    return {p:v for p,v in out.items() if v}


def validate(tag, data):
    weights, ops, perm, signs = data
    C = cartan(tag[-2:])
    peak=0
    records=[]
    for (i,s), A in sorted(ops.items()):
        for x,y in A:
            check(weights[x]==add(weights[y],C[i],s),"root weight")
        power=A
        j=1
        while power:
            check(j < len(weights) and all(v%factorial(j)==0 for v in power.values()),
                  "integral divided powers")
            records.append((i,s,j,sorted((x,y,v//factorial(j)) for (x,y),v in power.items())))
            peak=max(peak,j)
            power=mul(power,A)
            j+=1
    for i in range(len(C)):
        for j in range(len(C)):
            P,Q=ops[i,1],ops[j,-1]
            A,B=mul(P,Q),mul(Q,P)
            diag={(h,h):v[i] for h,v in enumerate(weights) if v[i] and i==j}
            check(all(A.get(k,0)-B.get(k,0)==diag.get(k,0) for k in A.keys()|B.keys()|diag.keys()),"bracket")
    raw=repr((weights,records,perm,signs)).encode()
    print(tag,len(weights),len(ops),peak,sha256(raw).hexdigest())


def source_tests(root, tables):
    base=root / "TauCeti/LinearAlgebra/RootSystem/SimplyConnectedRootDatum"
    for tag,suffix,name in (("E6","E6/MinusculeWeight","e6MinusculeWeight"),
                             ("E7","E7/MinusculeWeight","e7MinusculeWeight"),
                             ("3D4","D/TripledWeight/Basic","d4TripledWeight")):
        content=(base/(suffix+".lean")).read_text(encoding="utf8")
        block=content.split("def "+name+" :",1)[1].split(":=",1)[1].split("]]",1)[0]+"]"
        rows=[tuple(map(int,m.split(","))) for m in re.findall(r"!\[([-,0-9 \n]+)\]",block)]
        check(sorted(rows)==tables[tag][0],(tag,len(rows)))
        if tag=='3D4':
            p=content.split("def d4TripledTrialityPerm :",1)[1].split("![",1)[1].split("]",1)[0]
            check([rows.index(moved(x,[3,0,2,1])) for x in rows]==list(map(int,p.split(','))),tag)
        if tag=='E6':
            p=content.split("def e6MinusculeGraphDualIndex :",1)[1].split("![",1)[1].split("]",1)[0]
            check([rows.index(tuple(-v for v in moved(x,[5,1,4,3,2,0]))) for x in rows]
                  ==list(map(int,p.split(','))),tag)
    print("Three weight lists, 107 entries and both diagram permutations matched.")


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("--tau",type=Path)
    arg=cli.parse_args()
    print("type dimension signed-root-maps maximum-power generated-table-sha256")
    tables={}
    for tag in ("G2","F4","E6","E7","E8","2E6","3D4"):
        tables[tag] = geck(tag) if tag in ("G2","F4","E8") else minuscule(tag)
        validate(tag,tables[tag])
    print("Unsigned E6 and inverse D4 controls distinguished.")
    if arg.tau:
        source_tests(arg.tau,tables)


if __name__=="__main__":
    main()
