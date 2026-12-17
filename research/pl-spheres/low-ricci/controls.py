"""Rational checks of selected surgery estimates and of weaker variants.

No geometric existence inference is made from a finite arithmetic sample.
"""
from fractions import Fraction as F
from itertools import product


def require(p, note):
    if not p:
        raise ValueError(note)


def pullback():
    # F_k(z)=z+k^-6 sin(kz), delta g_k = dz^2/k.
    # Differentiating (1+k^-5 cos(kz))^2 six times at 0 gives
    # -2k-32 k^-4. All map derivatives through order 6 stay bounded.
    count = 0
    for k in (2,4,8,16,32,64,128):
        require(all(F(k**j,k**6)<=1 for j in range(7)),"map through six")
        require(F(1,k**5)<1,"orientation")
        sixth_at_zero = -2*k-F(32,k**4)
        require(sixth_at_zero/k==-2-F(32,k**5),"pullback derivative")
        count += int(abs(sixth_at_zero/k)>2)
    require(count==7,"six-only control")
    print("pullback controls above two",count)


def simultaneous():
    # Jets on the retained part, M=1, R=3/2, |grad R|=2^-20.
    # One may prescribe chi(3/2)=2^-25, chi'(3/2)=1/8 using a smooth
    # nonnegative derivative bump supported near 3/2, balancing its
    # integral with bumps on either side. Take zeta(t)=t^2 near zero.
    # At one point suppose N terms share this same low jet.
    R = F(3,2)
    chi,chip,gradR = F(1,2**25),F(1,8),F(1,2**20)
    x = chi*R*R                      # v_i/h^4
    y = (chip*R*R+2*R*chi)*gradR     # |grad v_i|/h^4
    require(4*x<y<5*x, "chosen low jet")
    checked = fails = 0
    for p in range(54,74,2):
        N = 2**p
        h = F(1,N)
        vp = (1+N*x**p)*h**(4*p)
        require(h**(4*p) < vp < (2*h**4)**p,"adaptive transition")
        # p-th power of |grad v|/h^4. No rounding of p-th roots.
        require((N*y*x**(p-1))**p <= (2*y)**p*(1+N*x**p)**(p-1),"adaptive exponent")
        checked += 1
        # Replace p by 2 for all N, keeping the h^8 regularizer.
        # At these jets the clipping is the identity, sin^2(v)<=v^2.
        v2 = (1+N*x*x)*h**8
        require((2*h**4)**2 < v2 < F(1,2)**2,"control unclipped")
        deficit = 4*(N*y*x)**2/(1+N*x*x)-R*(1+N*x*x)/2
        fails += int(deficit>50*N*x*x)
    require(fails==checked,"fixed-exponent control")
    print("simultaneous local jets",checked,
          "fixed-exponent excesses above 50 N x^2 h^8",fails)


def inv_jet(a):
    x,y,z=a
    return 1/x,-y/(x*x),2*y*y/(x*x*x)-z/(x*x)


def prod_jet(a,b):
    x,y,z=a
    r,s,t=b
    return x*r,y*r+x*s,z*r+2*y*s+x*t


def sum_jet(a,b):
    return tuple(x+y for x,y in zip(a,b))


def neg_jet(a):
    return tuple(-x for x in a)


def cap():
    # (value, first arclength derivative, second arclength derivative)
    good=bad_drift=bad_potential=0
    for m,n,j,k,l in product(range(1,4),range(4),range(-2,2),range(-1,2),range(-1,2)):
        u,v,w,y,z = F(m,2),F(n,3),F(j,2),F(k),F(l)
        U,D,H = (u,v,w),(v,w,y),(w,y,z)
        W = inv_jet(U)
        a = neg_jet(prod_jet(H,W))
        b = prod_jet(sum_jet((1,0,0),neg_jet(prod_jet(D,D))),prod_jet(W,W))
        d = sum_jet(b,neg_jet(a))
        ut = neg_jet(prod_jet(sum_jet(a,b),U))
        require(b[1]==-2*v*d[0]/u,"b derivative")
        require(2*u*ut[0]==2*v*v+2*u*w-2,"barrier PDE at fixed x")

        def dt(jfactor):
            # [partial_t,partial_rho]=2a partial_rho in the true case.
            vt = ut[1]+jfactor*a[0]*v
            wt = ut[2]+jfactor*(2*a[0]*w+a[1]*v)
            at = -wt/u+w*ut[0]/(u*u)
            bt = -2*v*vt/(u*u)-2*b[0]*ut[0]/u
            return bt-at
        lap = d[2]+2*v*d[1]/u
        rhs = (2*b[0]-6*(v/u)**2)*d[0]
        require(dt(2)-lap==rhs,"radial potential")
        bad_drift += int(dt(0)-lap!=rhs)
        bad_potential += int(dt(2)-lap!=(2*b[0]-4*(v/u)**2)*d[0])
        good += 1
    require(min(bad_drift,bad_potential)>0,"inactive cap controls")
    print("cap jets",good,"missing arclength commutator",bad_drift,
          "coefficient four in place of six",bad_potential)


def scales():
    # At R<=2, q/ell <= 1.01. Available time >= ell^2/10.
    allowance = F(1,20)/F(101,100)**2
    require(allowance>F(1,50),"crossing extension time")
    require(F(1,50)>F(1,200)+F(1,100),"backward step")
    require(allowance<F(1,10),"longer allowance unsupported")
    for a in (F(1,100),F(1,10),F(1),F(10),F(100)):
        require(F(1,2)/(3+3*a)>F(1)/(10+10*(a+F(1,100))),
                "extended scalar floor")
    # Terminal units use Q and cap units h^-2. Convert from the same
    # physical duration, squared length and terminal scalar, independently.
    for Q,h in product((13,37),(F(1,2),F(1,13))):
        lam = 1/(h*h*Q)
        dt,ds = F(2,11),F(3,11)
        require(dt/(h*h)==lam*(dt*Q),"elapsed units")
        require(ds**2/(h*h)==lam*(ds**2*Q),"squared length units")
        require(Q*h*h==1/lam,"scalar units")
        require(dt/(h*h)!=(dt*Q)/lam,"inverted scaling control")
    print("minimum rescaled time",allowance,"requested",F(1,50))


if __name__=="__main__":
    pullback()
    simultaneous()
    cap()
    scales()
