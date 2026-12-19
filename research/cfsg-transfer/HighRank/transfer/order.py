"""Verify the linear equations and two eliminations of Seventeen.md.
Reads columns.txt against the counters and row checks of columns.py.
Run columns.py independently for the exhaustive part.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
from columns import verify_matrix, transpose, reject, require, KEYS


def load():
    lines = (Path(__file__).parent / "columns.txt").read_text(encoding="utf8").splitlines()
    labels = [list(map(int,line.split())) for line in lines[3:-1]]
    require([v[0] for v in labels] == list(range(1,25)), "row numbers")
    A = [v[1:] for v in labels]
    verify_matrix(A)
    require([v[:2] for v in A] == KEYS, "row keys")
    return A


def gauss(rows):
    B = {}
    for row in rows:
        a = [F(x) for x in row]
        for i in sorted(B):
            if a[i]:
                a = [x-a[i]*y for x,y in zip(a,B[i],strict=True)]
        j = next((k for k,x in enumerate(a) if x),None)
        if j is not None:
            B[j] = [x/a[j] for x in a]
    return len(B)


def equations(A):
    # The last variable of the second system is 40320/[G:C(i)].
    # Determine the Galois partner at fourteen, allowing a row sign.
    require(A[17][12] != 0, "14 pair")
    conjugate = A[17][:]
    conjugate[11] += conjugate[12]
    conjugate[12] *= -1
    matches = [(j,s) for j,row in enumerate(A,1) for s in (1,-1)
               if [s*x for x in row]==conjugate]
    require(matches==[(19,1)], "signed Galois mate")

    def row(n,coefs):
        return [coefs.get(i,0) for i in range(1,n+1)]
    N = [210,0,54,12,0,6,0,0,0] + [0]*8
    left = transpose(A) + [row(24,{18:1,19:-1})]
    right = [r+[-n] for r,n in zip(transpose(A),N,strict=True)]
    right += [row(25,{18:1,19:-1})]
    right += [row(25,{i:1}) for i,r in enumerate(A,1) if r[0]==0]
    targets = [
        {5:1,23:-1,20:1},
        {15:1,20:-1,3:1,5:5},
        {4:1,14:-1,20:1,3:-4,5:-5},
        {1:1,14:1,18:-2,20:1,3:1,5:2},
        {16:1,18:-1,3:1},
    ]
    more = [
        {3:4,20:4,25:-3},
        {5:1,3:-1,23:-1},
        {15:1,20:-7,23:5,25:4},
        {14:1,20:-12,23:7,25:7},
        {4:2,20:-4,23:4,25:-1},
        {1:4,18:-8,20:40,23:-20,25:-27},
        {16:2,18:-2,20:-2,25:1},
    ]
    require(gauss(left)==gauss(left+[row(24,c) for c in targets]),"degrees")
    require(gauss(right)==gauss(right+[row(25,c) for c in more]),"coefficients")
    squares = {j:A[j-1][0]**2 for j in [1,3,4,5,14,15,16,18,20,23]}
    require(squares == {1:1,3:49,4:784,5:196,14:3969,15:3136,16:2025,18:100,
                        20:11025,23:441}, "squares")
    return gauss(left),gauss(right)


class Poly(tuple):
    """Rational coefficients in increasing order. Remove high zero terms."""
    def __new__(cls,c):
        x = list(map(F,c)) if isinstance(c,(tuple,list)) else [F(c)]
        while x and x[-1]==0:
            x.pop()
        return tuple.__new__(cls,x)

    def __neg__(s):
        return Poly([-x for x in s])

    def __add__(s,t):
        t = Poly(t)
        r = [F(0)]*max(len(s),len(t))
        for u in [s,t]:
            for i,x in enumerate(u):
                r[i] += x
        return Poly(r)

    __radd__ = __add__

    def __sub__(s,t):
        return s+(-Poly(t))

    def __rsub__(s,t):
        return -s+t

    def __mul__(s,t):
        t = Poly(t)
        r = [F(0)]*(len(s)+len(t))
        for i,x in enumerate(s):
            for j,y in enumerate(t):
                r[i+j] += x*y
        return Poly(r)

    __rmul__ = __mul__

    def norm(s):
        if not s:
            return s
        t = lcm(*(x.denominator for x in s))
        q = gcd(*(int(x*t) for x in s))
        return s*F(t,q if s[-1]>0 else -q)

    def __mod__(s,t):
        require(bool(t),"zero divisor")
        while len(s)>=len(t):
            s -= t*Poly([0]*(len(s)-len(t))+[s[-1]/t[-1]])
        return s

    def __repr__(s):
        return '['+' '.join(map(str,s))+']'


def pgcd(s,t):
    while t:
        s,t = t,(s%t).norm()
    return s.norm()


def numerator(terms):
    a,b = Poly(0),Poly(1)
    for x,y in terms:
        require(bool(Poly(y)), "zero denominator polynomial")
        a,b = a*Poly(y)+Poly(x)*b,b*Poly(y)
    return a.norm()


def sc(k,z):
    return k*z[0],z[1]


def eliminate():
    X = Poly([0,1])
    # X = q/p.  s = T/M and h = U/M.
    M = 9-225*X
    T = X*(225*X-5)
    U = F(4,3)*(T+M)
    z3 = (49*M,T)
    z5 = (196*M,T+X*M)
    z15 = (3136*M,(7-5*X)*M-4*U)
    z14 = (3969*M,(12-7*X)*M-7*U)
    z4 = (784*M,(2-2*X)*M+U*F(1,2))
    v = numerator([z15,(-11025,1),z3,sc(5,z5)])
    w = numerator([z4,sc(-1,z14),(11025,1),sc(-4,z3),sc(-5,z5)])
    g = pgcd(v,w)
    require(g==Poly([0,-1,27]), "first gcd")
    print("ratio",v,w,g)
    r = -g[1]/g[2]
    s = r*(225*r-5)/(9-225*r)
    h = F(4,3)*(1+s)
    # Now X = p.  w denotes the eighteenth entry of the second system.
    d3,d5,d14 = 49/s,196/(s+r),3969/(12-7*r-7*h)
    w = (1+X*(10-5*r-F(27,4)*h))*F(1,2)
    z18 = (100,w)
    z16 = (2025,w+X*(1-h/2))
    v = numerator([(1,1),(d14+11025+d3+2*d5,X),sc(-2,z18)])
    j = numerator([z16,sc(-1,z18),(d3,X)])
    g = pgcd(v,j)
    require(g==Poly([-63,55]), "second gcd")
    p = -g[0]/g[1]
    print("scale",v,j,g)
    print("ratio,s,h,p",r,s,h,p)
    m = 40320/(h*p)
    require(m==22275 and m*40320==898128000,"order")
    print("index",m,"order",m*40320)
    return {1:F(1), 3:d3/p, 20:11025/p, 23:441/(r*p),
            18:100/((1+p*(10-5*r-F(27,4)*h))/2)}, m*40320


def degrees(A,values,order):
    D = [1,22,231,252,770,770,896,896,1750,3520,3520,4500,
         4752,5103,5544,8019,8019,8250,8250,9625,9856,9856,10395,10395]
    require(all(D[j-1]==x for j,x in values.items()), "specified degrees")
    require(D[17]==D[18] and D[6]==D[7], "equal degrees")
    require(all(sum(x*y for x,y in zip(row,D))==0 for row in transpose(A)), "orthogonality")
    require(sum(x*x for x in D)==order, "degree norm")
    C = transpose(A)
    C += [[int(i==18)-int(i==19) for i in range(1,25)]]
    C += [[int(i==j) for i in range(1,25)] for j in values]
    require(A[6]==A[7] and gauss(C)==23, "residual line")
    print("degree rank",gauss(C),"norm",order)
    print("degrees",*D)


if __name__ == "__main__":
    A = load()
    print("ranks", *equations(A))
    degrees(A,*eliminate())
    A[17],A[18] = A[18],A[17]
    A[17][12] = 0
    reject(equations,A)
    reject(numerator,[(1,0)])
    print("negative checks 2")
