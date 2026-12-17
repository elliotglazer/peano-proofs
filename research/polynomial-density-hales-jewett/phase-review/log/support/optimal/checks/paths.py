#!/usr/bin/env python3
"""PC-X05. Adaptive q=3 signs, norm and wave expansion over Z[zeta_6]."""
from itertools import product
from math import comb


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def add(a,b):
    return (a[0]+b[0], a[1]+b[1])


def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],
            a[0]*b[1]+a[1]*b[0]+a[1]*b[1])


def conj(a):
    return (a[0]+a[1],-a[1])


def total(terms):
    z = (0,0)
    for t in terms:
        z = add(z,t)
    return z


def root(e):
    return ((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))[e%6]


def paths(u,D):
    # Use powers of two weights normalised at each stage by a common factor.
    branches = []
    for seq in product((0,1),repeat=u):
        w = [1]*len(D)
        exponents = []
        for j,sigma in enumerate(seq):
            votes = [sum(w[i] for i,target in enumerate(D) if target[j]==2*h)
                     for h in range(3)]
            forecast = 2*votes.index(max(votes))
            if sigma:
                w = [v*(1 if row[j]==forecast else 2) for row,v in zip(D,w)]
            exponents.append((forecast+3*sigma)%6)
        branches.append((tuple(exponents),seq))
    return branches


def wave(a,x):
    return root(sum(ai*xi for ai,xi in zip(a,x)))


def value(table,x):
    return total(mul(z,wave(a,x)) for a,z in table.items())


def convolve(table,other):
    result = {}
    for a,z in table.items():
        for b,w in other.items():
            key = tuple((i+j)%6 for i,j in zip(a,b))
            result[key] = add(result.get(key,(0,0)),mul(z,w))
    return result


def run():
    u = 5
    D = ((0,2,4,0,2),(4,2,0,0,4),(2,0,2,4,0),(0,4,4,2,0))
    radius = 2
    branches = paths(u,D)
    words = list(product((0,1),repeat=u))
    K = 2**u
    require(len(branches)==K,"tree size")
    for a,_ in branches:
        for b,_ in branches:
            dot = total(mul(wave(a,x),conj(wave(b,x))) for x in words)
            require(dot==((K,0) if a==b else (0,0)), "wave basis")

    codes = set()
    success = []
    for a,seq in branches:
        for i,b in enumerate(D):
            edits = tuple((j,seq[j]) for j in range(u) if a[j]!=b[j])
            if len(edits)<=radius:
                code = (i,edits)
                require(code not in codes,"ambiguous error encoding")
                success.append(a)
                codes.add(code)
                break
    bound = len(D)*sum(2**j*comb(u,j) for j in range(radius+1))
    require(1<len(success)<K and len(success)<=bound,"success count")
    require(any(any(x%2 for x in a) for a in success),"odd palette correction")
    print("adaptive outcomes",K,"successful",len(success),"bound",bound,
          "distinct error codes",len(codes))
    wrong = 0
    for y in range(4):
        # Lower assignments y are sliced before applying the normalized effect.
        f = {x:(-1)**((y>0)*sum(x[j]*x[j+1] for j in range(u-1))
                        +y*x[0]+(y//2)*x[4]+(y>1)*x[0]*x[1]*x[3]) for x in words}
        A = {a:total(mul((f[x],0),conj(wave(a,x))) for x in words) for a in success}
        # G = Re(A_* f). Clear its denominator 2K.
        T = A.copy()
        for a,z in A.items():
            key = tuple((-e)%6 for e in a)
            T[key] = add(T.get(key,(0,0)),conj(z))
        proj = sum(mul(z,conj(z))[0] for z in A.values())
        G = {x:value(T,x) for x in words}
        require(all(z[1]==0 for z in G.values()), "real projection")
        # p = proj / K^2 = sum fG / (2K^2).
        require(2*proj==sum(f[x]*G[x][0] for x in words),"inner product scale")
        require(sum(g[0]**2 for g in G.values())<=4*K*proj,"contraction")
        wrong += int(sum(g[0]**2 for g in G.values())>4*proj)

        # A toy real cubic stands for the ramp polynomial. Expand on the same
        # palette and restore the denominator (2K)^3 in every coefficient.
        coeffs = [3,-7,2,1]
        expanded = {}
        power = {(0,)*u:(1,0)}
        for j,c in enumerate(coeffs):
            for a,z in power.items():
                t = mul(z,(c*(2*K)**(3-j),0))
                expanded[a] = add(expanded.get(a,(0,0)),t)
            power = convolve(power,T)
        require(len(expanded)<=(1+2*len(success))**3,"term count")
        for x in words:
            val = sum(c*G[x][0]**j*(2*K)**(3-j) for j,c in enumerate(coeffs))
            require(value(expanded,x)==(val,0),"sum before phase")
        print("slice",y,"scaled p",proj,"denominator",K**2,"terms",len(expanded))
    require(wrong>0,"omitted denominator control")
    print("PASS  negative controls: odd palette lacks signs, missing normalization")


if __name__ == "__main__":
    run()
