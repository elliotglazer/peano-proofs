"""Independent finite diagnostics for the B1/B2 review. Python 3.10+."""
from itertools import product, combinations
from collections import Counter
from check_fusion import binary

if not __debug__:
    raise RuntimeError("run with assertions enabled")


def words():
    # Verification in Z[lambda^+-1,L^+-1,C^+-1], with L=lambda^a and C=lambda^c.
    # A semidirect pair acts as a translation by f, then records the exponent d.
    # Here composition (f,d)*(g,e)=(f+lambda^d*g,d+e).
    zero = (0,0,0)
    one = (1,0,0)
    a,c = (0,1,0),(0,0,1)
    def scalar(i):
        return (i,0,0)
    def add(*vs):
        return tuple(map(sum,zip(*vs)))
    def neg(v):
        return tuple(-x for x in v)
    def poly(*terms):
        h = Counter()
        for k,v in terms:
            h[v]+=k
        return {v:k for v,k in h.items() if k}
    def s(j):
        return ({},scalar(j) if isinstance(j,int) else j)
    def t(j):
        _,e = s(j)
        return (poly((1,e),(-1,zero)),e)
    def word(*factors):
        d = zero
        terms = []
        for g,e in factors:
            terms.extend((k,add(d,v)) for v,k in g.items())
            d = add(d,e)
        return poly(*terms),d
    def minus(r,h):
        P,d = r
        Q,e = h
        assert d==e
        return poly(*[(k,v) for v,k in P.items()],*[(-k,v) for v,k in Q.items()])
    assert word(s(3),t(-2),s(-1))==word(t(1),s(2),t(-3))
    assert word(s(2))==word(t(3),s(-1),t(-2),s(3),t(-1))
    assert word(s(-1),t(2),s(-1))==word(t(1),s(-2),t(1))
    # In section 5.3 substitute -b=a+c, then compare the translation difference.
    P = minus(word(t(1),s(add(a,c)),t(1)),word(s(c),t(2),s(a)))
    Q = poly((1,zero),(1,add(one,a,c)),(-1,c),(-1,add(c,one)))
    assert P==poly(*[(k,add(v,one)) for v,k in Q.items()],*[(-k,v) for v,k in Q.items()])
    P = minus(word(s(a),t(neg(add(a,one)))),word(t(neg(add(c,one))),s(c)))
    assert P==poly(*[(-k,add(v,neg(add(c,one)))) for v,k in Q.items()])
    print("B1 words: 3 substitutions and 2 cancellation identities over integer Laurent polynomials")


def arrays(m,n):
    # Enumerate signed constituent triples up to introducing new names in order.
    # Only equal signs can meet, so a triple is represented by a set of names.
    cells = []
    counts = [0,0]
    def check(used):
        if len(cells)==m*n:
            counts[0]+=1
            rows = [set.intersection(*cells[i*n:i*n+n]) for i in range(m)]
            cols = [set.intersection(*cells[j::n]) for j in range(n)]
            if not all(len(U)==1 for U in rows+cols):
                return
            priv = [c-rows[k//n]-cols[k%n] for k,c in enumerate(cells)]
            assert all(len(U)==1 for U in priv)
            assert len(set.union(*(rows+cols+priv)))==m+n+m*n
            counts[1]+=1
            return
        r,s = divmod(len(cells),n)
        req,forbid = [],set()
        for k,C in enumerate(cells):
            if k//n==r or k%n==s:
                req.append(C)
            else:
                forbid.update(C)
        for size in range(4):
            for old in combinations(set(range(used))-forbid,size):
                C = set(old)|set(range(used,used+3-size))
                if all(len(C&D)==1 for D in req):
                    cells.append(C)
                    check(used+3-size)
                    cells.pop()
    check(0)
    assert counts[0]>0 and counts[0]==counts[1]
    print(f"B1 signed array {m}x{n}: {counts[0]} ordered encodings all have a unique common entry per row/column")


def action():
    # PΓL2(8) = SL2(8) semidirect the three field automorphisms.
    # The point at infinity is 8. All arrays use ordinary composition.
    mult = binary(3,0b1011)
    pts = range(9)
    e = tuple(pts)
    def mul(f,g):
        return tuple(f[g[i]] for i in pts)
    def inv(g):
        return tuple(g.index(i) for i in pts)
    def conj(f,g):
        return mul(mul(inv(g),f),g)
    def power(g,n):
        t = e
        for i in range(n):
            t=mul(t,g)
        return t
    def group(gens):
        got = {e}
        todo = [e]
        for x in todo:
            for y in gens:
                z = mul(x,y)
                if z not in got:
                    todo.append(z)
                    got.add(z)
        return frozenset(got)
    def fixed(X):
        return {i for i in pts if all(g[i]==i for g in X)}
    def normalizer(H,X):
        return {g for g in H if all(conj(x,g) in X for x in X)}
    def stab(H,*ix):
        return {x for x in H if all(x[i]==i for i in ix)}
    def invol(H):
        return {g for g in H if g!=e and mul(g,g)==e}
    flip = (8,)+tuple(mult[x].index(1) for x in range(1,8))+(0,)
    scalar = tuple(mult[2])+(8,)
    frost = tuple(mult[x][x] for x in range(8))+(8,)
    u = tuple(x^1 for x in range(8))+(8,)
    G = group([flip,scalar,frost,u])
    B,D = stab(G,8),stab(G,8,0)
    I = invol(B)
    assert (len(G),len(B),len(D),len(I))==(1512,168,21,7)
    assert all(len(stab(G,i,j))==21 for i,j in combinations(pts,2))
    assert len({(g[8],g[0]) for g in G})==72 and u in I
    J = {x for x in D if conj(x,flip)==inv(x)}
    assert len(J)==len(I) and all({conj(v,d) for d in J}==I for v in I)
    C,D7 = group([frost]),group([scalar])
    assert len(C)==3 and len(D7)==7
    assert fixed(D7)=={0,8} and fixed(C)=={0,1,8}
    reps = {frozenset(conj(x,d) for x in C) for d in D}
    assert len(reps)==7 and all(any(v in normalizer(G,X) for X in reps) for v in I)
    assert not I&normalizer(G,D7)
    N = normalizer(G,C)
    T = fixed(C)
    assert len(N)==18 and len({(g[8],g[0]) for g in N})==6
    assert all(len(stab(G,i,j,k))==3 for i,j,k in combinations(pts,3))
    assert all(len(fixed([x]))==1 for x in invol(G))
    assert len(invol(N))==3 and all(len(invol(stab(N,j)))==1 for j in T)
    assert all(power(mul(mul(i,j),k),9)!=e for i,j,k in product(invol(N),repeat=3))
    assert all({conj(x,v) for x in D}&D=={x for x in D if mul(x,v)==mul(v,x)} for v in I)
    print("B2 action: order 1512, pair stabilizer 21, regular at 3, nonregular at 7, rank-one triple normalizer 18")


def char3():
    # F81=F3[z]/(z^4+z^3+z^2+z+1). Encode field elements as 4 ternary digits.
    def encode(v):
        return sum((x%3)*3**i for i,x in enumerate(v))
    def encode_product(a,b):
        w = [0]*5
        for i,j in product(range(4),repeat=2):
            w[(i+j)%5]+=a[i]*b[j]
        return encode(t-w[4] for t in w[:4])
    v = [[x//3**i%3 for i in range(4)] for x in range(81)]
    plus = [[encode(x+y for x,y in zip(a,b)) for b in v] for a in v]
    times = [[encode_product(a,b) for b in v] for a in v]
    assert all(len(set(r))==81 for r in times[1:])
    def dot(a,b):
        t=0
        for x,y in zip(a,b):
            t=plus[t][times[x][y]]
        return t
    def mul(A,B):
        return tuple(tuple(dot(a,b) for b in zip(*B)) for a in A)
    def scale(A,k):
        return tuple(tuple(times[x][k] for x in a) for a in A)
    def minus(A,B):
        return tuple(tuple(plus[x][times[2][y]] for x,y in zip(a,b)) for a,b in zip(A,B))
    def rank(A):
        a=[list(row) for row in A]
        n=0
        for j in range(len(a[0])):
            if not any(row[j] for row in a[n:]):
                continue
            i=next(i for i in range(n,len(a)) if a[i][j])
            a[i],a[n]=a[n],a[i]
            inv=times[a[n][j]].index(1)
            for i in range(n+1,len(a)):
                k=times[2][times[inv][a[i][j]]]
                a[i]=[plus[x][times[y][k]] for x,y in zip(a[i],a[n])]
            n+=1
        return n
    def mat(f):
        return tuple(tuple(f(i,j) for j in range(5)) for i in range(5))
    I=mat(lambda i,j:int(i==j))
    def power(A,j):
        t=I
        for _ in range(j):
            t=mul(t,A)
        return t
    roots=[1,3,9,27,80]
    assert [times[3][x] for x in roots]==roots[1:]+roots[:1]
    Y=mat(lambda i,j:roots[i] if i==j else 0)
    Z=mat(lambda i,j:int(i==(j+1)%5))
    T=mat(lambda i,j:roots[(i*j+i*(i-1)//2)%5])
    cube=power(T,3)
    assert cube[0][0] and scale(I,cube[0][0])==cube
    t=next(x for x in range(81) if times[times[times[x][x]][x]][cube[0][0]]==1)
    T=scale(T,t)
    assert power(T,3)==I
    assert mul(Y,T)==mul(T,Z) and mul(Z,T)==mul(T,mul(power(Y,4),power(Z,4)))
    def U(A):
        return mul(mul(power(T,2),A),T)
    def flat(A):
        return tuple(x for a in A for x in a)
    basis=[mul(power(Y,i),power(Z,j)) for i,j in product(range(5),repeat=2)]
    assert rank([flat(A) for A in basis])==25
    M=[flat(minus(U(minus(U(A),A)),minus(U(A),A))) for A in basis]
    d=rank(M)
    assert d==8 and d>4
    r=rank(power(minus(T,I),2))
    assert r>0
    print(f"B2 normalizer: genuine order-3 action on 5-group, rank (U-1)^2 = {d} > 4, rank (T-1)^2 = {r}")


def prime(n):
    return n>=2 and all(n%d for d in range(2,n) if d*d<=n)


def paired_orders():
    """Classify the integer ratios before invoking any character-family argument."""
    from fractions import Fraction as Fr

    # Use only the implications from a witness and the free action of the cyclic prime.
    def scalar(base,dim):
        theta=Fr((dim-2)*(dim**(base-1)-1),(dim-1)*dim**(base-1))
        m=(base**dim-1)//(base-1)
        # A missing witness already gives c=1, u=m. This pair also passes the bound.
        limit=Fr(dim*m,base**(dim-1))/theta
        possible=set()
        for c in range(1,int(limit)+1,2*dim):
            for d in range(1,int(limit/c)+1):
                if c*d>=limit or m%d:
                    continue
                u=m//d
                if u%dim==1:
                    possible.add((c,u))
        return possible

    def split(base,dim):
        theta=Fr((dim-2)*(dim**(base-1)-1),(dim-1)*dim**(base-1))
        u0=((base-1)//2)**(dim-1)
        limit=Fr(dim*u0,base**(dim-1))/theta
        return {(c,u0//d) for c in range(1,int(limit)+1,2*dim)
                for d in range(1,int(limit/c)+1)
                if c*d<limit and u0%d==0 and u0//d%2==1 and u0//d%dim==1}

    pairs=split_cases=0
    primes=[n for n in range(3,102,2) if prime(n)]
    for q,p in combinations(primes,2):
        pairs+=1
        m=(p**q-1)//(p-1)
        v=(q**p-1)//(q-1)
        e=p*q
        assert not split(q,p) and scalar(q,p)=={(1,v)}
        expected={(1,m//(q if p%q==1 else 1))}
        if (p,q)==(5,3):
            expected.add((7,31))
        assert scalar(p,q)==expected
        candidates=split(p,q)
        if candidates:
            split_cases+=1
            assert q==3 and p%12==11 and candidates=={(1,((p-1)//2)**2)}
        assert v>2*p*q*q and (p==5 or v>e**2)
        assert (2*p+1)*v>4*e**2 and v>2*e
        for c,u in expected|candidates:
            assert u>p and q*v>p*u
            if c!=1:
                assert Fr(q-1,e)-Fr(1,p*v)>Fr(q,u)
            else:
                assert Fr(q-1,e)-Fr(1,p*v)-Fr(1,q*u)>Fr(1,2*e)>Fr(q,u*p**q)
                if u!=m:
                    assert p>2*q
                    assert Fr(m,u)<=(9 if q==3 else (q-2)**2)
            if (c,u) in expected and u<=e:
                assert (p,q,u)==(7,3,19) and (u*u-1)%e
    print(f"B1 order bounds: {pairs} prime pairs through 101, {split_cases} surviving diagonal candidates")


def singular():
    """Test each r-element of GL(2,r) on the three singular projective lines."""
    for r in (5,11):
        # Coordinates (x,y) represent the diagonal exponents (x,y,-x-y).
        points=[(1,j) for j in range(r)]+[(0,1)]
        bad={k for k,(x,y) in enumerate(points) if (x*y*(x+y))%r==0}
        assert len(bad)==3
        def point(a,b):
            if a%r==0:
                assert b%r
                return r
            return (b*pow(a,-1,r))%r
        total=0
        for a,b,c,d in product(range(r),repeat=4):
            # An r-element in dimension two is unipotent by the characteristic.
            if (a+d)%r!=2 or (a*d-b*c)%r!=1:
                continue
            total+=1
            f=[point(a*x+b*y,c*x+d*y) for x,y in points]
            assert len(set(f))==r+1
            x=bad
            for i in range(1,r):
                x={f[t] for t in x}
                if x&bad:
                    break
            else:
                raise AssertionError((r,a,b,c,d))
        assert total==r*r
        print(f"B1 singular lines: {total} actions on {r+1} lines at r={r}, all admit a returning power")


def graded_scalar():
    """Free prime action on each graded piece of a nonabelian group of class three."""
    # UT4(11) represented by the entries (12,23,34,13,24,14).
    r=11
    def mul(x,y):
        a,b,c,d,f,g=x
        A,B,C,D,F,G=y
        return tuple(k%r for k in (a+A,b+B,c+C,d+D+a*B,f+F+b*C,g+G+a*F+d*C))
    def auto(x):
        return tuple(a*(3**i)%r for a,i in zip(x,(1,1,1,2,2,3)))
    e=(0,)*6
    samples=[tuple(int(j==i) for j in range(6)) for i in range(6)]
    samples.extend(x for x in product((0,1,10),repeat=6) if sum(x)!=1)
    for x in samples:
        assert all(auto(mul(x,y))==mul(auto(x),auto(y)) for y in samples[:6])
        z=x
        for _ in range(5):
            z=auto(z)
        assert z==x and (x==e or auto(x)!=x)
        powers=[e]
        for j in range(r):
            powers.append(mul(powers[-1],x))
        assert powers[-1]==e
        if x!=e and auto(x) in powers:
            j=powers.index(auto(x))
            grade=next(i for a,i in zip(x,(1,1,1,2,2,3)) if a)
            assert j==pow(3,grade,r)
    print(f"B1 graded scalars: {len(samples)} sample elements of UT4(11), cyclic multipliers agree in all grades")


if __name__=="__main__":
    words()
    arrays(2,4)
    arrays(4,2)
    paired_orders()
    singular()
    graded_scalar()
    action()
    char3()
