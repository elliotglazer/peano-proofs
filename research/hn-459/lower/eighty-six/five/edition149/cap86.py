"""Exact continuation at n=86. Run with Python 3.12 on the pinned archive."""
from fractions import Fraction as Q
import sys
from pathlib import Path
from hashlib import sha256

def load(root):
    folder=root/'research/hn-85/proof'
    pin=sha256((folder/'dual85.py').read_bytes().replace(b'\r\n',b'\n')).hexdigest()
    if pin!='9bbfaddec6b385076284695e5b8fc9a09593ebd26bbd034ba3626740ebb7ab16':
        raise ArithmeticError('version mismatch')
    print('Pinned predecessor',pin)
    sys.path.insert(0,str(folder))
    import dual85
    if Path(dual85.__file__).resolve()!= (folder/'dual85.py').resolve():
        raise ArithmeticError('module mismatch')
    return dual85

t=9775; T=10000
u=(Q(64257,T),Q(158205,T))
eta=Q(-337,T)
beta=Q(-35140,T)
newD=(170,86,170,86)

def cost(c,x,y,far=False,unit=False):
    # Lower bound in units of 1/(2tT*SCALE) for the modified potential.
    S,P,Y,U=d.S,d.P,d.Y,d.U
    WW=d.WW
    d.require(0<=x<=y<=6*S and (not far or c==0))
    m=(x+y)//2
    h=y-m
    ps=d.phi(m)
    values=tuple((max(0,a-(d.D1[j]*P*h+S-1)//S),b+(d.D1[j]*P*h+S-1)//S)
                 for j,(a,b) in enumerate(ps))
    if unit:
        d.require(x==y==S)
        V=tuple((v,v) for v in U)
    else:
        V=d.interval_points(x,y,far)
    out=(c+2*int(far))*d.SCALE*2*t*T
    for j,(a,b) in enumerate(values):
        w,z=V[j]
        l=int(u[j]*Y)
        out+=2*WW[j]*(86*c*t*t*(a-2*P)*Y**2-T*T*max((l+w)**2,(l+z)**2)*b)
    for k in range(2,6):
        out-=2*WW[k]*max(z*z for z in V[k])*P*T*T
    if c:
        tri,half=d.near_angles(m,h)
        total=0
        for j,(a,b) in enumerate(values):
            total+=WW[j]*(d.min_product(V[j],(a,b))+d.lower(U[j],2*P-b,2*P-a))
        for k in range(2,6):
            a,b=tri[k-2]
            out-=WW[k]*newD[k-2]*c*b*Y**2*t*t
            total+=WW[k]*(d.min_product(V[k],half[k-2])+d.lower(U[k],a,b))
        out+=2*t*T*(1 if unit else 2)*c*(total*Y-d.OFF)
    return out-2*t*T*int(d.SCALE*eta)*int(unit)


def shortpair(d,goal):
    # Each complementary pair has one diagonal of length at most sqrt(2).
    ctr=[0,0,0]
    def visit(x,y,depth):
        ctr[0]+=1
        ctr[1]=max(ctr[1],depth)
        if cost(2,x,y)+cost(2,*d.reflect(x,y))>=2*goal:
            ctr[2]+=1
            return
        if y-x<=1:
            raise ArithmeticError(('unresolved complementary pair',x,y))
        m=(x+y)//2
        visit(x,m,depth+1)
        visit(m,y,depth+1)
    visit(0,1+d.isqrt(2*d.S*d.S),0)
    d.require(cost(2,d.S,d.S,unit=True)+cost(2,*d.reflect(d.S,d.S))>=2*goal)
    print('pair check 2 short side, boxes, depth, leaves',ctr)

def check(d):
    h=2*sum(w*z for w,z in zip(d.W[:2],d.U[:2]))/d.Y+sum(w*z for w,z in zip(d.W[2:],d.U[2:]))/d.Y
    d.require(h==Q(20643,1328000))
    d.require(all(int(v*d.Y)==v*d.Y for v in u))
    d.require(d.SCALE*eta==int(d.SCALE*eta) and d.SCALE*beta==int(d.SCALE*beta))
    for z,(a,b,c),du,eu in zip(d.TEMP,d.DEN,d.D1,d.D2):
        d.require(0<a<b and c*z<du*a and c*z*z<2*eu*a)
    goal=int(beta*d.SCALE)*2*t*T
    d.controls()
    d.triple_test()
    d.cost=cost
    for c in (0,1):
        d.pair_test(c,goal=goal)
    shortpair(d,goal)
    d.pair_test(0,True,goal=goal)
    # Every exception of smallest order to m<=5n+42 has degree at least six.
    for n in range(3,87):
        m=5*n+43
        journal=n*(n-1)-Q(4*(37*m-155*(n-2)),9)
        conf=n*(n-1)-Q(4*(73*m-305*(n-2)),18)
        d.require(conf>=journal)
        if n<=80:
            d.require(20*m-55*n>conf)
            continue
        d.require(20*m-55*n+14*(n-7)>conf)
        D=eta+2*h+(n-2)*d.G+2*sum(w*(n*v-Q(86*t,T)) for w,v in zip(d.W,u))-Q(t,2*T)*sum(w*j for w,j in zip(d.W[2:],newD))
        low=m*D+Q(n*(n-1),2)*beta
        d.require(D>0 and low>conf)
        print(n,m,'D',D,'lower',low,'journal',journal,'conference',conf,'margin',low-conf)
    print('PASS')
if __name__=='__main__':
    d=load(Path(sys.argv[1]).resolve())
    check(d)
