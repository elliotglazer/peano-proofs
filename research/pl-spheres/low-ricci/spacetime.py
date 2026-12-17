"""Exact finite jets for the space-time curvature identity.

A formal metric at a point has g(0)=I and evenly scaled integral spatial
Taylor coefficients through degree six. Solve the formal equation
g_t=-2 Ric through parabolic order six. The two time slices used
in constructing the jets are coefficients of the Taylor series,
not a numerical approximation to a smooth solution.

An entirely local check, with no inference to existence or a general
tensor identity. No external libraries, files or random inputs.
"""
from itertools import product, combinations
from functools import lru_cache


def require(ok, data):
    if not ok:
        raise ValueError(data)


# x,y,z,h occupy four nibbles. The digit just above them records degree,
# counting the time increment h twice. The evaluation time is 1/2.
B = 1 << 16
X = range(3)
T = 3
V = range(4)
step = tuple(B*(1+(j==T))+(1 << (4*j)) for j in V)
one = {0:1}


def add(*fs):
    h = {}
    for f in fs:
        for k,v in f.items():
            h[k] = h.get(k,0)+v
    return {k:v for k,v in h.items() if v}


def scale(f,s,den=1):
    out = {}
    for k,v in f.items():
        a,b = divmod(s*v,den)
        require(not b, ("non-integral coefficient",k,v,s,den))
        if a:
            out[k] = a
    return out


def cut(f,order):
    edge = (order+1)*B
    return {k:v for k,v in f.items() if k<edge}


def mul(f,g,order):
    edge = (order+1)*B
    h = {}
    for k,v in f.items():
        if k>=edge:
            continue
        for j,w in g.items():
            if k+j<edge:
                h[k+j] = h.get(k+j,0)+v*w
    return {k:v for k,v in h.items() if v}


def derivative(f,i):
    out = {}
    for k,v in f.items():
        n = (k >> (4*i)) & 15
        if n:
            out[k-step[i]] = v*n
    return out


def origin(f):
    return f.get(0,0)


def input_metric(seed):
    """g(0)=I. Coefficients are deterministic and symmetric in the two slots."""
    f = {}
    x = seed
    for i in X:
        for j in range(i,3):
            p = {0:1} if i==j else {}
            for a,b,c in product(range(7),repeat=3):
                if 0<a+b+c<=6:
                    x = (48271*x) % 2147483647
                    v = 16*((x%7)-3)
                    if v:
                        p[a*step[0]+b*step[1]+c*step[2]] = v
            f[i,j] = f[j,i] = p
    return f


def inverse(g):
    # Inverse up to degree five. Every nonconstant term has degree >= 1.
    delta = {(i,j):(one if i==j else {}) for i,j in product(X,repeat=2)}
    diff = {ij:add(delta[ij],scale(g[ij],-1)) for ij in delta}
    prev = accum = delta
    for j in range(5):
        prev = {(a,b):add(*(mul(diff[a,k],prev[k,b],5) for k in X))
                for a,b in delta}
        accum = {ij:add(accum[ij],prev[ij]) for ij in delta}
    for a,b in delta:
        require(add(*(mul(g[a,k],accum[k,b],5) for k in X))==delta[a,b],"inverse")
    return accum


def christoffel(g,inv):
    raw = {(a,i,j):scale(add(derivative(g[a,j],i),derivative(g[a,i],j),
                              scale(derivative(g[i,j],a),-1)),1,2)
           for a,i,j in product(X,repeat=3)}
    return {(k,i,j):add(*(mul(inv[k,a],raw[a,i,j],5) for a in X))
            for k,i,j in product(X,repeat=3)}


def curvature(C,k,i,j,l,axes,order):
    # Component k of R(partial_i, partial_j)partial_l.
    return cut(add(derivative(C[k,j,l],i),scale(derivative(C[k,i,l],j),-1),
                   *(mul(C[k,i,b],C[b,j,l],order) for b in axes),
                   *(scale(mul(C[k,j,b],C[b,i,l],order),-1) for b in axes)),order)


def ricci(C):
    return {(j,l):add(*(curvature(C,i,i,j,l,X,4) for i in X))
            for j,l in product(X,repeat=2)}


def solve(seed):
    g = input_metric(seed)
    for m in (1,2,3):
        inv = inverse(g)
        C = christoffel(g,inv)
        ric = ricci(C)
        if m==3:
            # The constant-in-space cubic time term is never differentiated
            # three times. Keep its equation as a numerator over three.
            cubic = {ij:-2*f.get(2*step[T],0) for ij,f in ric.items()}
            require(any(cubic.values()),"third variation accidentally zero")
            break
        for ij,f in ric.items():
            p = {k+step[T]:v for k,v in f.items() if (k>>(4*T)) & 15 == m-1}
            g[ij] = add(g[ij], scale(p,-2,m))
    for ij in ric:
        require(ric[ij]==ric[ij[::-1]],"Ricci symmetry")
        residual = add(derivative(g[ij],T), scale(ric[ij],2))
        require(all(k==2*step[T] for k in residual),"formal Ricci flow")
        require(residual.get(2*step[T],0)==-cubic[ij],"formal top coefficient")
    return g,inv,C,ric


def sample(seed):
    g,inv,C,ric = solve(seed)
    scalar = add(*(mul(inv[ij],ric[ij],4) for ij in ric))
    fac = {0:1,step[T]:-2,2*step[T]:4}  # 1/(2t)
    G = {(k,i,j):C.get((k,i,j),{}) for k,i,j in product(V,repeat=3)}
    for i,k in product(X,repeat=2):
        G[k,i,T] = G[k,T,i] = scale(add(fac if i==k else {},
                                 *(mul(inv[k,a],ric[i,a],4) for a in X)), -1)
    for k in X:
        G[k,T,T] = scale(add(*(mul(inv[k,a],derivative(scalar,a),3)
                                for a in X)), -1,2)
    G[T,T,T] = scale(fac,-3)

    pairs = tuple(combinations(V,2))
    slots = tuple(ij+kl for ij,kl in product(pairs,repeat=2))
    S = {inds:{} for inds in product(V,repeat=4)}
    for i,j in pairs:
        for l in V:
            z = [curvature(G,a,i,j,l,V,2) for a in X]
            for k in X:
                F = add(*(mul(g[k,a],z[a],2) for a in X))
                S[i,j,k,l],S[j,i,k,l] = F,scale(F,-1)
                if l==T:
                    S[i,j,T,k],S[j,i,T,k] = scale(F,-1),F
    for i,j,k,l in product(V,repeat=4):
        require(S[i,j,k,l]==S[k,l,i,j],"pair symmetry")
        require(S[i,j,k,l]==scale(S[i,j,l,k],-1),"second skew")
        require(not add(S[i,j,k,l],S[j,k,i,l],S[k,i,j,l]),"cyclic")

    # The trace comparison is independent of the evolution calculation.
    raw = {inds:origin(value) for inds,value in S.items()}
    D = {inds:origin(value) for inds,value in G.items()}
    for j,l in product(V,repeat=2):
        value = sum(raw[i,j,i,l] for i in X)
        if j==l==T:
            require(2*value==origin(derivative(scalar,T))+2*origin(scalar),
                    "time trace")
        elif T in (j,l):
            require(2*value==origin(derivative(scalar,min(j,l))),"mixed trace")
        else:
            require(value==origin(ric[j,l]),"spatial trace")

    def switch(inds,k,a):
        return inds[:k]+(a,)+inds[k+1:]

    @lru_cache(None)
    def first(p,inds):
        # Spatial first derivatives need one further spatial derivative.
        L = int(p!=T)
        parts = [cut(derivative(S[inds],p),L)]
        for k,i in enumerate(inds):
            for a in V:
                x = G[a,p,i]
                if x:
                    parts.append(scale(mul(x,S[switch(inds,k,a)],L),-1))
        return add(*parts)

    def lap(inds):
        return sum(
            origin(derivative(first(p,inds),p))
            -sum(D[a,p,p]*origin(first(a,inds)) for a in V)
            -sum(D[a,p,i]*origin(first(p,switch(inds,k,a)))
                 for k,i in enumerate(inds) for a in V)
            for p in X)

    def reaction(i,j,k,l):
        return sum(raw[i,j,p,q]*raw[k,l,p,q]
                   +2*(raw[i,p,k,q]*raw[j,p,l,q]-raw[i,p,l,q]*raw[j,p,k,q])
                   for p,q in product(X,repeat=2))

    active, half, sign, drift = 0,0,0,0
    for inds in slots:
        x = origin(first(T,inds))
        y = lap(inds)
        z = reaction(*inds)
        a = raw[inds]
        require(x-y==4*a+z,(seed,inds,"evolution",x,y,z,a))
        active += int(bool(a))
        half += int(x-y!=2*a+z)
        sign += int(x-y!=4*a-z)
        drift += int(origin(derivative(S[inds],T))-y!=4*a+z)
    require(min(half,sign,drift)>0,"inactive controls")
    print(seed,len(slots),active,half,sign,drift)


if __name__=="__main__":
    print("seed entries active wrong-factor wrong-Q partial-time")
    for seed in (1,11,41):
        sample(seed)
