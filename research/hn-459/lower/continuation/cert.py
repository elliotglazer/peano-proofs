"""Exact continuation at n=85. Run with Python 3.12 on the pinned archive."""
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

t=9893; T=10000
u=(Q(64690,T),Q(159215,T))
eta=Q(-346,T)
beta=Q(-35140,T)
newD=(168,85,168,85)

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
        out+=2*WW[j]*(85*c*t*t*(a-2*P)*Y**2-T*T*max((l+w)**2,(l+z)**2)*b)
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

def bound(d):
    h=2*sum(w*z for w,z in zip(d.W[:2],d.U[:2]))/d.Y+sum(w*z for w,z in zip(d.W[2:],d.U[2:]))/d.Y
    coeff=eta+2*h+83*d.G+170*sum(w*(v-Q(t,T)) for w,v in zip(d.W,u))-Q(t,2*T)*sum(w*n for w,n in zip(d.W[2:],newD))
    print('h',h,'coefficient',coeff,'beta',beta)
    return coeff

def area():
    w,z=Q(143,145),Q(1,12)
    r=Q(17320508,10**7)
    d.require(r*r<3)
    def atan(x,n):
        return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
    lo=2*atan(z,4)
    hi=2*atan(z,5)
    pl=16*atan(Q(1,5),10)-4*atan(Q(1,239),11)
    ph=16*atan(Q(1,5),11)-4*atan(Q(1,239),10)
    s=Q(24,145)
    I=Q(7,4)*w*s+(Q(1,4)-2*w*w)*lo+(2*w*w+Q(1,2))*ph/6-r*(Q(5,4)*w*w-Q(3,2)*w+1)
    B=(hi-w*s-r*(1-w)**2)/2
    p=4*(I+B/2)/(pl*w*w)
    lim=Q(12050,10**6)
    d.require(p<lim and 6-464*lim==Q(4088,10000) and 497*lim<6)
    print('pA+2pB <=',p,'<',lim,'probability >',6-464*lim)

def controls85(d,goal):
    # Exact endpoint violation for the rejected scaling with tau=1.
    lim=1-2*Q(85,84)*sum(d.A)
    lim-=sum(q*Q(n,2*oldD)for q,n,oldD in zip(d.B,newD,d.NB))
    lim+=2*(Q(20643,1328000)-d.G)
    d.require(lim==Q(-51732531,14525000) and lim<d.BETA)
    print('Rejected tau=1 and old beta at c=1 and r tending to zero',lim)
    # Reject an untenably strong pair threshold in the new test.
    if cost(0,d.S,d.S,unit=True)>=0:
        raise ArithmeticError('invalid unit cost')
    d.require(goal==int(d.SCALE*beta)*2*t*T)
    print('Rejected zero lower bound for the unit-pair potential.')

if __name__=='__main__':
    d=load(Path(sys.argv[1]).resolve())
    d.require(all(int(v*d.Y)==v*d.Y for v in u))
    d.require(d.SCALE*eta==int(d.SCALE*eta) and d.SCALE*beta==int(d.SCALE*beta))
    D=bound(d)
    d.controls()
    d.triple_test()
    d.cost=cost
    goal=int(beta*d.SCALE)*2*t*T
    for c in range(2):
        d.pair_test(c,goal=goal)
    shortpair(d,goal)
    d.pair_test(0,True,goal=goal)
    for m in range(459,466):
        lower=D*m+3570*beta
        journal=7140-Q(4*(37*m-155*83),9)
        conf=7140-Q(4*(73*m-305*83),18)
        print(m,'lower',lower,'journal',journal,'conference',conf,'gap',(journal-lower)/4,flush=True)
    d.require(D>0 and lower>journal and lower+D>conf-Q(4*73,18))
    area()
    controls85(d,goal)
    print('PASS')
