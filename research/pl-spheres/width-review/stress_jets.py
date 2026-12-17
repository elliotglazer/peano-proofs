"""Rational jet and exponent checks for width. No external input."""
from fractions import Fraction as F
from itertools import product


def require(ok, data):
    if not ok:
        raise ValueError(data)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def combine(x,y,a,b):
    return tuple(a*c+b*d for c,d in zip(x,y))


def mat(M,g):
    return tuple(dot(row,g) for row in M)


def rank(M):
    det=M[0][0]*M[1][1]-M[0][1]**2
    return 2 if det else int(M[0][0]+M[1][1]>0)


def local(X,Y,A,B,p,eta):
    # Stationary jets in normal frames. Pick the trace-free Hessian
    # (A,B;B,-A), solve the tension equation, then recompute all quantities.
    M=((dot(X,X),dot(X,Y)),(dot(X,Y),dot(Y,Y)))
    e=F(M[0][0]+M[1][1],2)
    l=(p-1)/(1+e)
    H0=(dot(A,X)+dot(B,Y),dot(B,X)-dot(A,Y))
    s=1+l*M[0][0]/2
    t=l*M[0][1]/2
    u=1+l*M[1][1]/2
    det=s*u-t*t
    require(det>0,"indeterminate gradient")
    g=((u*H0[0]-t*H0[1])/det,(s*H0[1]-t*H0[0])/det)
    tau=combine(X,Y,-l*g[0],-l*g[1])
    h=((combine(A,tau,1,F(1,2)),B),(B,combine(A,tau,-1,F(1,2))))
    U=(X,Y)
    G=tuple(sum(dot(h[i][j],U[j]) for j in range(2)) for i in range(2))
    require(G==g,"gradient")
    require(combine(h[0][0],h[1][1],1,1)==tau,"tension")
    MG=mat(M,G)
    V=combine(X,Y,*G)
    r=e+eta
    tn=2*(dot(A,A)+dot(B,B))
    hn=sum(dot(a,a) for row in h for a in row)
    require(hn==tn+dot(tau,tau)/2,"trace split")
    L=hn-dot(tau,tau)+(l-1/r)*(dot(G,G)-dot(tau,V))
    D=l*dot(G,G)+l*l*dot(MG,G)/2+l*l*dot(MG,MG)/(4*r)
    residual=tn-dot(H0,H0)/r
    require(residual>=0 and D>=0 and L==D+residual,"Bochner cancellation")
    wrong=hn-dot(tau,tau)+(-l-1/r)*(dot(G,G)-dot(tau,V))
    # Compute the two entries of div(S)/a and df/a independently.
    for j in range(2):
        div=sum(dot(h[i][i],U[j])+dot(U[i],h[i][j])+
                l*G[i]*(M[i][j]-(e if i==j else 0)) for i in range(2))-G[j]
        require(div==-e*l*G[j],"stress divergence")
    return rank(M), int(wrong<0), int(wrong!=D+residual), int(bool(dot(tau,tau)))


def trace(X,Y,curv):
    M=((dot(X,X),dot(X,Y)),(dot(X,Y),dot(Y,Y)))
    e=F(M[0][0]+M[1][1],2)
    j2=M[0][0]*M[1][1]-M[0][1]**2
    b2=e*e-j2
    ij=((0,1),(0,2),(1,2))
    minors=tuple((X[i]*Y[j]-X[j]*Y[i])**2 for i,j in ij)
    require(sum(minors)==j2 and b2>=0,"Cauchy-Binet")
    KJ2=dot(minors,curv)
    R=2*sum(curv)
    Ric=[sum(c for c,pair in zip(curv,ij) if i in pair) for i in range(3)]
    lhs=sum(r*(x*x+y*y) for r,x,y in zip(Ric,X,Y))
    err=lhs-R*e/2-(KJ2/e if e else 0)
    H=max(map(abs,curv))
    require(err>=0 or err*err<=9*H*H*b2,"trace constant")
    if b2==0:
        require(err==0,"conformal equality")
    return (int(err<0),int(err<0 and err*err>4*H*H*b2),
            int(err<0 and err*err==9*H*H*b2))


def tails():
    # p=11/10, e=2^(10 n^2)-1 on a set of area 2^(-11 n^2-k).
    # Energy and exponent derivative divided by log(2).
    print("k n upper-mass lower-mass logarithmic-mass/log(2)")
    last=0
    for k in (1,2,3,4,5,6):
        n=2**k
        power=11*n*n
        m=F(1,2**(power+k))
        energy=m*(2**power-1)
        deriv=m*2**power*10*n*n
        require(F(1,2*n)<energy<F(1,n),"small energy")
        require(deriv==10*n and deriv>last,"divergent derivative")
        last=deriv
        # For a negative multiplier, replacing a positive integrand by
        # an upper clipping increases the result on this patch.
        clipped=m*min(2**power*10*n*n,10)
        require(-deriv < -clipped and deriv>clipped, "clip sign")
        print(k,n,F(1,n),F(1,2*n),deriv)


def metrics():
    # In normalized cylindrical coordinates compare symmetric matrices by
    # Sylvester's leading minors. Use exact rational positive margins.
    def gt(a,x,y,b,z,c):
        # [a x y; x b z; y z c]
        return a>0 and a*b-x*x>0 and a*b*c+2*x*y*z-a*z*z-b*y*y-c*x*x>0
    total=wrong=0
    eps=F(1,100)
    xi=F(1,50)
    # Input: I+E, E with entries <=eps/4 in absolute value.
    for germs in product((-1,0,1),repeat=6):
        e=tuple(x*eps/4 for x in germs)
        I=(1,0,0,1,0,1)
        g=combine(I,e,1,1)
        require(gt(*combine(g,I,1,eps-1)),"old metric lower bound")
        for lam in (F(0),F(1,2),F(1)):
            target=combine(g,I,lam*(1-xi)**2,(1-lam)*(1-xi)**2)
            require(gt(*combine(g,target,1,-1)),"strict interpolation")
        # Without radial or angular slack, some choices expand.
        wrong+=int(any(g[i]<1 for i in (0,3,5)))
        total+=1
    require(0<wrong<total,"metric controls")
    print("metric jets",total,"actual expansions without slack",wrong)


if __name__=="__main__":
    vectors=((0,0,0),(1,0,0),(0,1,0),(0,0,-2),(1,1,0),(1,2,-1),(-2,1,0))
    traceless=tuple(vectors[j] for j in (0,1,4,5))
    nr=[0,0,0]
    low=wrong=active=0
    for args in product(vectors,vectors,traceless,traceless,
                        (F(1001,1000),F(11,10)),(F(1,8),F(1,10000))):
        r,a,b,c=local(*args)
        nr[r]+=1
        low+=a
        wrong+=b
        active+=c
    require(low>0 and min(nr)>0 and active,"weak control")
    print("Bochner/stress ranks",*nr,"nonzero tensions",active,
          "wrong signs",wrong,"negative cases",low)
    rows=neg=small=equal=0
    for x,y,curv in product(vectors,vectors,product((-1,0,1),repeat=3)):
        a,b,c=trace(x,y,curv)
        rows+=1
        neg+=a
        small+=b
        equal+=c
    require(min(neg,small,equal)>0,"trace controls")
    print("Ricci trace",rows,"negative gaps",neg,"coefficient-two failures",small,
          "coefficient-three extremizers",equal)
    tails()
    metrics()
