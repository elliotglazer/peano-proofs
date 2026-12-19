"""Finite witnesses for parity of the v2 catalogue. Standard Python 3.10+."""
from itertools import product
from hashlib import sha256
from pathlib import Path
from collections import defaultdict
from math import factorial, lcm
import json

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def data(name, expected):
    raw = (Path(__file__).parent / "data" / name).read_bytes()
    assert sha256(raw).hexdigest() == expected
    return json.loads(raw)


def sporadic():
    rows = data("words.json", "49deba8cdf3efdaafbc7f5da4c3053b41745c6ae8dbeac0a8806197c4fb5d198")["rows"]
    assert len(rows) == 26
    images = {
        # All arrays act on the right. Each product is read in word order.
        "M11": [[int(t,16) for t in p] for p in ("3498705a162","758634921a0")],
        "M12": [[0,1,4,2,7,3,9,5,6,10,11,8],[2,0,5,1,8,6,3,10,9,4,7,11]],
        "M22": [[0,2,3,4,6,8,1,12,9,13,5,7,17,10,18,19,11,16,20,14,15,21],
                [1,4,7,9,6,0,8,12,2,14,3,5,13,11,18,10,19,21,20,17,16,15]]
    }
    # The supplied M11 arrays use ordinary function composition.
    def inv(f):
        return [f.index(i) for i in range(len(f))]
    images["M11"] = list(map(inv, images["M11"]))
    def order(p):
        lengths=[]
        for i in range(len(p)):
            a,j=1,p[i]
            while j!=i:
                a+=1
                j=p[j]
            lengths.append(a)
        return lcm(*lengths)
    for i,row in enumerate(rows):
        name,ng,words = row["name"],row["generators"],row["words"]
        assert all(0<=k<2*ng for w in words for k in w)
        if name in images:
            p,q=images[name]
            domain=list(range(len(p)))
            assert sorted(p)==sorted(q)==domain and ng==2
            signed=(p,inv(p),q,inv(q))
            def evaluate(w):
                r=domain
                for k in w:
                    r=[signed[k][j] for j in r]
                return r
            assert all(evaluate(w)==domain for w in words)
            probe,d={"M11":((0,2),8),"M12":((2,),6),"M22":((0,0,0,2),8)}[name]
            assert order(evaluate(probe))==d and d%2==0
            print(name, "even-order word",probe,"order",order(evaluate(probe)))
        elif name=="J2":
            assert ng==2 and [0,2,0,3,1,3] in words
            print(name, "braid")
        else:
            remaining=set(range(ng))
            used=[]
            for _ in range(ng):
                if len(remaining)<=1:
                    break
                for number,word in enumerate(words):
                    v=[k for k in word if k//2 in remaining]
                    if len({k//2 for k in v})!=1:
                        continue
                    h=abs(sum(1-2*(k%2) for k in v))
                    if h and not h&(h-1):
                        remaining.remove(v[0]//2)
                        used.append((v[0]//2,number,h))
                        break
                else:
                    raise AssertionError(name)
            assert len(remaining)<=1
            print(name,"(generator,relator,power)",used)


# Sparse integer matrices. p=0 means no reduction.
def red(M,p):
    return {k:w for k,v in M.items() if (w:=(v%p if p else v))}


def mul(X,Y,p=0):
    rows=defaultdict(list)
    for (j,k),v in Y.items():
        rows[j].append((k,v))
    out=defaultdict(int)
    for (i,j),a in X.items():
        for k,b in rows[j]:
            out[i,k]+=a*b
    return red(out,p)


def prod(*factors,p=0):
    w=factors[0]
    for a in factors[1:]:
        w=mul(w,a,p)
    return red(w,p)


def unit(n):
    return {(i,i):1 for i in range(n)}


def value(coeffs,t,p):
    out=defaultdict(int)
    for d,m in enumerate(coeffs):
        for ij,v in m.items():
            out[ij]+=v*t**d
    return red(out,p)


def powers_of_two(A,n,p,bound=32):
    for d in (1,2,4,8,16,32):
        if A==unit(n):
            return d
        if d>=bound:
            break
        A=mul(A,A,p)
    return 0


def cartan(t):
    n=int(t[-1])
    C=[[2*int(i==j) for j in range(n)] for i in range(n)]
    edges={"D4":[(0,2),(1,2),(2,3)],"F4":[(0,1),(1,2),(2,3)],"G2":[(0,1)]}
    for i,j in edges.get(t,[(0,2),(1,3)]+[(k,k+1) for k in range(2,n-1)]):
        C[i][j]=C[j][i]=-1
    if t=="F4":
        C[1][2]=-2
    if t=="G2":
        C[1][0]=-3
    return C


def root_tables(tag):
    t=tag[-2:]
    C=cartan(t)
    r=len(C)
    n={"E6":27,"E7":56,"E8":248,"G2":14,"F4":52,"2E6":54,"3D4":24}[tag]
    roots=t in ("E8","G2","F4")
    basis=[tuple(int(i==j) for i in range(r)) for j in range(r)]
    def add(x,y,a):
        return tuple(u+a*v for u,v in zip(x,y))
    def wt(x):
        if not roots:
            return x
        return tuple(sum(x[j]*C[j][i] for j in range(r)) for i in range(r))
    L=basis.copy() if roots else [basis[i] for i in {"E6":[0],"E7":[6],"D4":[0,1,3]}[t]]
    for x in L:
        for i,scalar in enumerate(wt(x)):
            y=add(x,basis[i] if roots else C[i],-scalar)
            if y not in L:
                L.append(y)
                assert len(L)<=n
    pos=len(L)
    if tag=="2E6":
        L.extend([tuple(-v for v in x) for x in L])
    off=r if roots else 0
    assert len(L)==len(set(L))==n-off
    index={x:j+off for j,x in enumerate(L)}
    signed={}
    for i,s in product(range(r),(1,-1)):
        op={}
        if roots:
            a=basis[i]
            b=tuple(s*u for u in a)
            op[i,index[tuple(-u for u in b)]]=1
            for j,val in enumerate(C[i]):
                if val:
                    op[index[b],j]=abs(val)
            for x in L:
                y=add(x,a,s)
                if y in index:
                    h=1
                    while add(x,a,-s*h) in index:
                        h+=1
                    op[index[y],index[x]]=h
        else:
            for j,x in enumerate(L):
                if x[i]==-s:
                    op[index[add(x,C[i],s)],j]=1 if j<pos else -1
        coeffs=[unit(n)]
        power=op
        for k in range(1,n+1):
            if not power:
                break
            assert all(v%factorial(k)==0 for v in power.values())
            coeffs.append({ij:v//factorial(k) for ij,v in power.items()})
            power=mul(power,op)
        assert not power
        signed[i,s]=coeffs
    return n,signed


def witness(tag,A,B,n,p):
    d=powers_of_two(A,n,p)
    AB,BA=mul(A,B,p),mul(B,A,p)
    assert d>1 and AB!=BA, (tag,p,d,AB==BA)
    key=min(k for k in set(AB)|set(BA) if AB.get(k,0)!=BA.get(k,0))
    print(tag,"char",p or "Z","order",d,"noncommuting entry",key,AB.get(key,0),BA.get(key,0))


def classical():
    def x(a):
        return unit(2) | {(0,1):a}
    def y(a):
        return unit(2) | {(1,0):a}
    w=prod(x(1),y(-1),x(1))
    assert powers_of_two(w,2,0)==4
    witness("classical",w,x(1),2,0)
    def comm(t):
        return prod(x(1),y(t),x(-1),y(-t),p=3)
    witness("classical",comm(1),comm(-1),2,3)


def exceptional():
    # Fixed nodes in the order of the paper's integral cases.
    for tag,i in zip(("G2","F4","E6","E7","E8","2E6","3D4"),(1,0,0,0,0,1,2)):
        n,signed=root_tables(tag)
        def x(i,s,t=1):
            return value(signed[i,s],t,p)
        p=0
        X=x(i,1)
        for j,s in signed:
            assert mul(x(j,s),x(j,s,-1))==unit(n)
        W=prod(X,x(i,-1,-1),X)
        assert powers_of_two(W,n,p) in (2,4)
        # Over Z, check an entry difference that survives in every field.
        A,B=mul(W,X),mul(X,W)
        assert any(abs(A.get(k,0)-B.get(k,0)) == 1 for k in set(A)|set(B))
        witness(tag,W,X,n,p)
        p=3
        def comm(t):
            return prod(x(i,1),x(i,-1,t),x(i,1,-1),x(i,-1,-t),p=p)
        witness(tag,comm(1),comm(-1),n,p)
        if tag=="G2":
            continue
        p=2
        first,second={
            "F4":([0],[1]), "2E6":([1],[3]), "3D4":([0,1,3],[2])
        }.get(tag,([0],[2]))
        def folded(s):
            def combine(I):
                nodes=[x(j,s) for j in I]
                assert all(mul(a,b,2)==mul(b,a,2) for a,b in product(nodes,repeat=2))
                return prod(*nodes,p=p)
            f,g=combine(first),combine(second)
            assert mul(f,f,p)==mul(g,g,p)==unit(n)
            return prod(f,g,f,g,p=p)
        witness(tag,folded(1),folded(-1),n,p)


def half():
    tables=data("half-certificate.json","95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0")
    for tag in ["C2","G2","F4"]:
        entry=tables[tag]
        n,p=entry["n"],entry["p"]
        last=len(entry["exponents"])-1
        coeff={(i,s):[{(a,b):c for a,b,c in mat} for mat in data]
               for s,i,*data in entry["roots"]}
        def x(i,s,t=1):
            return value(coeff[i,s],t,p)
        def w(i,t=1):
            return prod(x(i,1,t),x(i,-1,-t),x(i,1,t),p=p)
        for i,s in coeff:
            assert mul(x(i,s),x(i,s,-1),p)==unit(n)
            assert mul(w(i),w(i,-1),p)==unit(n)
        def letter(i,s):
            if tag=="F4":
                return x(i,s)
            return prod(w(last-i),x(i,s),w(last-i,-1),p=p)
        def folded(s):
            f,g=letter(0,s),letter(last,s)
            assert mul(f,g,p)==mul(g,f,p)
            return mul(f,g,p)
        X,Y=folded(1),folded(-1)
        if tag!="G2":
            witness("half "+tag,X,Y,n,p)
        else:
            W=prod(X,Y,Y,X,p=p)
            witness("half "+tag,W,X,n,p)
        if tag=="F4":
            V=prod(w(1),w(2),w(1),w(2),p=p)
            assert V==prod(w(2),w(1),w(2),w(1),p=p)
            assert mul(V,V,p)==unit(n)
            A=prod(X,V,X,V,p=p)
            B=prod(Y,V,Y,V,p=p)
            witness("Tits",A,B,n,p)


if __name__=="__main__":
    sporadic()
    classical()
    exceptional()
    half()
