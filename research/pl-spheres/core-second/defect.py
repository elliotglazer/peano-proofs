"""Optional finite-N test of the exact defect in harnack.md.

Use diagonal metrics only and their first and second coordinate jets.
The last coordinate is time. Evaluate on cigar flow times flat space.
"""
from fractions import Fraction as F
from itertools import product

class Jet:
    def __init__(self,value,gradient,hessian):
        self.v,self.d,self.dd = F(value),gradient,hessian
    def lift(self,c):
        if isinstance(c,Jet):
            return c
        return Jet(c,[0]*n,[[0]*n for _ in ix])
    def __add__(self,other):
        a,b = self,self.lift(other)
        return Jet(a.v+b.v,[a.d[i]+b.d[i] for i in ix],
                   [[a.dd[i][j]+b.dd[i][j] for j in ix] for i in ix])
    __radd__=__add__
    def __mul__(self,other):
        a,b = self,self.lift(other)
        return Jet(a.v*b.v,[a.d[i]*b.v+a.v*b.d[i] for i in ix],
                   [[a.dd[i][j]*b.v+a.v*b.dd[i][j]+a.d[i]*b.d[j]+a.d[j]*b.d[i]
                    for j in ix] for i in ix])
    __rmul__=__mul__
    def inv(self):
        a = self
        return Jet(1/a.v,[-a.d[i]/a.v**2 for i in ix],
                   [[(2*a.d[i]*a.d[j]-a.v*a.dd[i][j])/a.v**3 for j in ix] for i in ix])

def coord(x,j):
    return Jet(x,[int(i==j) for i in ix],[[0]*n for _ in ix])

def check(a,b,*info):
    if a!=b:
        raise ArithmeticError(a,b,info)

def test(m,t0,A0,N,x0,y0):
    global n,ix
    n=m+1
    ix=range(n)
    sp=range(m)
    t,x,y=coord(t0,m),coord(x0,0),coord(y0,1)
    u=t+(-t0)
    A=A0*(1+4*u+8*u*u)
    q=(A+x*x+y*y).inv()
    g=[q,q]+[t.lift(1)]*(m-2)
    R=4*A*q
    C=2*t*t*R+m*t
    b=t0**2/(N+C.v)
    f=-F(N,2)*t.inv()
    G=[entry*t.inv() for entry in g]+[(N+C)*F(1,2)*(t*t*t).inv()]
    z=t.lift(0)
    def metric(i,j):
        return G[i] if i==j else z
    def gamma(k,i,j):
        return F(1,2)*(metric(k,i).d[j]+metric(k,j).d[i]-metric(i,j).d[k])
    def dgamma(a,k,i,j):
        return F(1,2)*(metric(k,i).dd[a][j]+metric(k,j).dd[a][i]-metric(i,j).dd[a][k])
    def r(i,j,k,l):
        return dgamma(i,k,j,l)-dgamma(j,k,i,l)+sum(
            (gamma(p,j,k)*gamma(p,i,l)-gamma(p,i,k)*gamma(p,j,l))/G[p].v for p in ix)
    def defect(i,j):
        ric=sum(r(p,i,p,j)/G[p].v for p in ix)
        hess=f.dd[i][j]-sum(gamma(p,i,j)*f.d[p]/G[p].v for p in ix)
        return ric+hess+metric(i,j).v/2
    B=[g[j].v*(1/(2*t0)+(R.v/2 if j<2 else 0)) for j in sp]
    wrong=[0]*4
    corr=C.d[m]/(2*(N+C.v))
    check(gamma(m,m,m)/G[m].v,-3/(2*t0)+corr,'time symbol')
    for i,j in product(sp,repeat=2):
        T=t0*r(i,m,j,m)
        B2=B[i]**2/g[i].v if i==j else 0
        E=defect(i,j)
        check(E,2*b*(B2+T),'spatial',i,j)
        wrong[0]+=int(E!=2*b*T)
    for i in sp:
        E=defect(i,m)
        check(E,b*B[i]*R.d[i]/g[i].v,'mixed',i)
        wrong[1]+=int(E!=-b*B[i]*R.d[i]/g[i].v)
    E=defect(m,m)
    control=b/2*sum(R.d[i]**2/g[i].v for i in sp)
    check(E,control,'temporal')
    wrong[2]+=int(E!=0)
    # Drop the 1/N correction only in the Hessian term.
    wrong[3]+=int(E+corr*f.d[m]!=control)
    return wrong

if __name__=='__main__':
    print('d cases spatial mixed temporal | omit B^2, mixed sign, omit grad, omit time-symbol correction')
    for d in (2,3):
        cases = product((F(1,2),F(3,2),F(2)), (1,2), (3,211), ((0,0),(1,2)))
        rows=[test(d,t,A,N,x,y) for t,A,N,(x,y) in cases]
        groups=[sum(s) for s in zip(*rows)]
        check(all(groups),True,'sensitivity')
        count=len(rows)
        print(d,count,d*d*count,d*count,count,'|',*groups)

