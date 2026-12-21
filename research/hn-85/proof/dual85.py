"""Exact certificate using triples of points and a unit edge."""
from fractions import Fraction as Q
from math import isqrt, lcm
from functools import lru_cache
from collections import Counter

N=84
M=458
S=1<<20
P=10**9
Y=10000*S
G=Q(1197,100000)
BETA=-Q(351370,100000)
ETA=Q(-3300,100000)
TEMP=(Q(7,10),Q(19,5))
L=(Q(13,2),Q(16))
A=tuple(Q(x,10000) for x in [9326, 9160])
B=tuple(Q(x,10000) for x in [1217, 6529, 100, 332])
NB=(N-1,N//2,N-1,N//2)
W=tuple(t/N for t in A)+tuple(t/j for t,j in zip(B,NB))
Z=lcm(*(x.denominator for x in W))
WW=tuple(int(x*Z) for x in W)
DATA=(
    (36713, -45573, 0, 0, 0, 0),
    (43503, -19658, 0, 0, 0, 0),
    (36712, -16549, -6304, -481, -6328, 49),
    (28590, -13862, -10261, -1276, 3934, 1221),
    (20192, -10917, -8266, -2256, 14139, 3814),
    (12470, -7753, -698, -3160, 15924, 8429),
    (6932, -4781, 7378, -3380, -22525, 14803),
    (4202, -1936, 12320, -2500, -47500, 17974),
    (4592, 389, 9099, -261, -55710, 20752),
    (7008, 1483, 2500, 2635, -47500, 17471),
    (9713, 1355, -2500, 4991, -37500, 15317),
    (10735, 1235, -2500, 5603, -7500, 7500),
    (9072, 2500, 8726, 4392, 32500, 2500),
    (6660, 3968, 14822, 2933, 37500, -2012),
    (4002, 6177, 22500, 1584, 37500, -5764),
    (1658, 10443, 32500, 1927, -37500, -6378),
    (1446, 11302, 23082, 3748, -47500, -2500),
    (-2500, 80000, -80000, 17500, -80000, -80000),
    (-7500, 62116, -2500, 17500, 80000, -62500),
    (-2025, 17344, 32500, 10201, 22500, 42450),
    (-5288, 17500, 17027, 7405, 32500, 17500),
    (-6442, 17899, 12500, 8189, 47500, 22500),
    (-22500, 72500, 11388, -11178, -80000, -72500),
    (-17500, 68714, 80000, 14852, -80000, -47500),
    (-19806, 57500, 57500, 19607, 80000, -52500),
    (-24623, 47500, 32500, 27500, 80000, 27500),
    (-42500, 66746, -12500, -10024, 80000, 4664),
    (-42500, 67500, 47884, -5517, 80000, 80000),
    (-39423, 80000, -67500, -6616, 80000, 80000),
    (-37500, 80000, 80000, -4424, -80000, 80000),
    (-37500, 80000, -80000, 22500, -80000, -80000),
    (-47500, 80000, -80000, -22500, 80000, -80000),
    (-49523, 72500, -80000, -26187, 80000, 80000),
    (-52500, 60578, -80000, -27500, 80000, 80000),
    (2500, 2500, 2500, 2500, 7500, 2500),
)
def require(ok):
    if not ok:
        raise ArithmeticError('failed exact test')


@lru_cache(None)
def table(x,far=False):
    if far:
        require(2*S<=x<=6*S)
        i=min(15,4*(x-2*S)//S)
        r=4*(x-2*S)-i*S
        i+=17
    else:
        require(0<=x<=2*S)
        i=min(15,8*x//S)
        r=8*x-i*S
    return tuple((S-r)*u+r*v for u,v in zip(DATA[i],DATA[i+1]))


def bounds(x,t,n=54):
    # Bounds on 1-J(t*x/S) from truncations at even n and odd n+1.
    require(n%2==0 and 2*(n+1)>6*t)
    p=(t.numerator*x)**2
    q=(2*t.denominator*S)**2
    a=0
    b=1
    for k in range(n,0,-1):
        a=p*(b-a)
        b*=q*k*k
    v=(2*t.denominator*S*(n+1))**2
    return a*v,a*v+p**(n+1),b*v


DEN=tuple(bounds(S,t) for t in TEMP)


@lru_cache(None)
def phi(x):
    require(0<=x<=6*S)
    out=[]
    for t,(u,v,b) in zip(TEMP,DEN):
        lo,hi,d=bounds(x,t)
        a=P*lo*b//(d*v)
        z=-(-P*hi*b//(d*u))
        require(0<=a<=z<=a+2)
        out.append((a,z))
    return tuple(out)


def lower(z,p,q):
    return z*(p if z>=0 else q)


def cheb(a,b):
    # Exact floor of P*T_k(a/b), k=2,...,5.
    require(0<b and -b<=a<=b)
    u,v=1,a
    o=[]
    w=b
    for k in range(2,6):
        u,v=v,2*a*v-b*b*u
        w*=b
        o.append(P*v//w)
    return o


def angular(x,y,c):
    if x==0:
        require(not any(c[2:]))
        return 0
    values=cheb(S*S+x*x-y*y,2*x*S)
    return sum(w*lower(e,t,t+1) for w,e,t in zip(WW[2:],c[2:],values))


@lru_cache(100000)
def corner(x,y,fx,fy):
    a,b=table(x,fx),table(y,fy)
    total=angular(x,y,a)+angular(y,x,b)
    for j,((p,q),(r,s)) in enumerate(zip(phi(x),phi(y))):
        total+=WW[j]*((a[j]+b[j])*P+lower(a[j]-b[j],p-s,q-r))
    return total


def curvature(x,far):
    # Bound on the second derivative of h along any segment of unit
    # maximum coordinate speed in a knot interval starting at x/S.
    a=table(x,far);b=table(x+S//8,far)
    top=[Q(max(abs(i),abs(j)),Y) for i,j in zip(a,b)]
    slope=[Q(8*abs(i-j),Y) for i,j in zip(a,b)]
    result=sum(W[j]*(2*slope[j]*(2*D1[j])+top[j]*2*D2[j]) for j in (0,1))
    if x==0:
        require(not any(top[2:]))
        return result
    v=2+Q(2*S,x)
    w=(1+2*v)*Q(S,x)
    for k in range(2,6):
        result+=W[k]*(2*slope[k]*k*k*v+top[k]*(k**2*w+(k**4-k**2)//3*v*v))
    return result


D1=(6,3)
D2=(3,6)


class Unresolved(ArithmeticError):
    pass


def triple_test(goal=G):
    out=Counter()
    scale=Z*Y*P
    def visit(x,y,h,fx,fy,d,err):
        if x>y+h+S or y>x+h+S or x+y+2*h<S:return
        out['boxes']+=1;out['max_depth']=max(out['max_depth'],d)
        # Intersect the square with |x-y|<=1<=x+y. Since the grid
        # divides one, every vertex of the polygon is a square corner.
        target=goal*scale+err*h*h
        for r in (x,x+h):
            for s in (y,y+h):
                if abs(r-s)<=S<=r+s and corner(r,s,fx,fy)<=target:
                    if h<2:
                        raise Unresolved(('unresolved',r,s,corner(r,s,fx,fy),target))
                    for xx in (x,x+h//2):
                        for yy in (y,y+h//2):
                            visit(xx,yy,h//2,fx,fy,d+1,err)
                    return
        out['leaves']+=1
    step=S//8
    c=[curvature(i*step,i>=16) for i in range(48)]
    for i in range(48):
        for j in range(i,48):
            visit(i*step,j*step,step,i>=16,j>=16,0,(c[i]+c[j])*scale/(4*S*S))
    print('triangle check',dict(out),flush=True)


SCALE=Z*Y*Y*P
OFF=int(SCALE*G)
BONUS=int(SCALE*ETA)
GOAL=int(SCALE*BETA)
U=tuple(c*S for c in DATA[-1])


def min_product(a,b):
    u,v=a
    p,q=b
    return min(u*p,u*q,v*p,v*q)


def interval_points(x,y,far):
    step=S//8
    rows=[table(x,far),table(y,far)]
    for v in range((x//step+1)*step,y,step):
        rows.append(table(v,far))
    return tuple((min(z),max(z)) for z in zip(*rows))


def near_angles(m,h):
    # T_k at 1-d^2/2 and d/2. Enclose by the derivative bound k^2.
    a=cheb(2*S*S-m*m,2*S*S)
    b=cheb(m,2*S)
    def surround(v,num,den):
        out=[]
        for k,t in enumerate(v,2):
            error=(k*k*num+den-1)//den
            out.append((max(-P,t-error), min(P,t+1+error)))
        return out
    return surround(a,2*h*P,S),surround(b,h*P,2*S)


def cost(c,x,y,far=False,unit=False):
    # Lower bound for W_c on x/S <= d <= y/S.
    require(0<=x<=y<=6*S and (not far or c==0))
    m=(x+y)//2
    h=y-m
    ps=phi(m)
    values=tuple((max(0,a-(D1[j]*P*h+S-1)//S),b+(D1[j]*P*h+S-1)//S)
                 for j,(a,b) in enumerate(ps))
    if unit:
        require(x==y==S)
        V=tuple((u,u) for u in U)
    else:
        V=interval_points(x,y,far)
    out=(c+2*int(far))*SCALE
    for j,(a,b) in enumerate(values):
        u,v=V[j]
        t=int(L[j]*Y)
        out+=WW[j]*(N*c*(a-2*P)*Y**2-max((t+u)**2,(t+v)**2)*b)
    for k in range(2,6):
        out-=WW[k]*max(z*z for z in V[k])*P
    if c:
        tri,half=near_angles(m,h)
        total=0
        for j,(a,b) in enumerate(values):
            total+=WW[j]*(min_product(V[j],(a,b))+lower(U[j],2*P-b,2*P-a))
        for k in range(2,6):
            a,b=tri[k-2]
            out-=WW[k]*NB[k-2]*c*b*Y**2
            total+=WW[k]*(min_product(V[k],half[k-2])+lower(U[k],a,b))
        out+=(1 if unit else 2)*c*(total*Y-OFF)
    return out-BONUS*int(unit)


def reflect(x,y):
    return isqrt(4*S*S-y*y),1+isqrt(4*S*S-x*x) if x else 2*S


def pair_test(c,far=False,goal=GOAL):
    out=Counter()
    def visit(x,y,d):
        out['boxes']+=1;out['max_depth']=max(out['max_depth'],d)
        a=cost(c,x,y,far)-goal
        if c==2:
            a+=cost(2,*reflect(x,y))-goal
        if a>=0:
            out['leaves']+=1
            return
        if y-x<2:
            raise Unresolved(('unresolved pair',c,x,y,Q(a,SCALE)))
        m=(x+y)//2
        visit(x,m,d+1)
        visit(m,y,d+1)
    visit(2*S if far else 0,6*S if far else 2*S,0)
    if not far:
        a=cost(c,S,S,unit=True)-goal
        if c==2:
            a+=cost(2,*reflect(S,S))-goal
        require(a>=0)
    print('pair check',c,far,dict(out),flush=True)


def constants():
    for t,(u,v,b),d,e in zip(TEMP,DEN,D1,D2):
        require(0<u<v and b*t<d*u and b*t*t<2*e*u)
    require(SCALE*BETA==GOAL and SCALE*G==OFF and SCALE*ETA==BONUS)
    require(all(t*Y==int(t*Y) for t in L))
    h=2*sum(w*u for w,u in zip(W[:2],U[:2]))/Y+sum(w*u for w,u in zip(W[2:],U[2:]))/Y
    print('h(1,0)',h)
    n=82
    cap=n*(n-1)-Q(4*(37*M-155*(n-2)),9)
    alt=n*(n-1)-Q(4*(73*M-305*(n-2)),18)
    require(22*M-66*n>max(cap,alt))
    print('small',n,22*M-66*n,cap,alt)
    for n in (83,84):
        coeff=2*sum(w*(n*l/N-1) for w,l in zip(A,L))-sum(B)+(n-2)*G+2*h+ETA
        lower=coeff*M+n*(n-1)//2*BETA
        upper=n*(n-1)-Q(4*(37*M-155*(n-2)),9)
        conference=n*(n-1)-Q(4*(73*M-305*(n-2)),18)
        require(coeff>0 and lower>5100>=max(upper,conference))
        require(20*M-55*n+12*(n-6)>max(upper,conference))
        print('n',n,'coefficient',coeff,'lower',lower,'journal',upper,
              'conference',conference,flush=True)


def controls():
    for t in (Q(-1),Q(-4,5),Q(0),Q(3,5),Q(1)):
        exact=(2*t*t-1,4*t**3-3*t,8*t**4-8*t*t+1,16*t**5-20*t**3+5*t)
        require(cheb(t.numerator,t.denominator)==[int((P*x)//1) for x in exact])
    for j,t in enumerate(TEMP):
        for x in (0,S,2*S,3*S,6*S):
            z=-(t*x/S)**2/4
            c=Q(1)
            total=0
            for k in range(1,55):
                c*=z/(k*k)
                total-=c
            a,b,d=bounds(x,t)
            require(total==Q(a,d) and total-c*z/55**2==Q(b,d))
            if x==S:
                lo,hi=phi(x)[j]
                require(lo<=P<=hi)
    for i,values in enumerate(DATA[:-1]):
        x=i*S//8 if i<=16 else 2*S+(i-17)*S//4
        require(table(x,i>=17)==tuple(S*q for q in values))
    require(table(2*S)!=table(2*S,True) and U!=table(S))
    # The two artificially strengthened inequalities must be rejected.
    for f in (lambda:triple_test(Q(1)),lambda:pair_test(1,goal=0)):
        try:
            f()
        except Unresolved:
            continue
        raise ArithmeticError('invalid threshold was accepted')
    print('controls passed',flush=True)


if __name__=='__main__':
    constants()
    controls()
    triple_test()
    for c in (0,1,2):
        pair_test(c)
    pair_test(0,True)
