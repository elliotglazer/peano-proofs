"""Exact arithmetic diagnostics for 'Purity on the sphere and a
nine-chromatic unit-distance graph in three dimensions'.

Python 3.11+, no arguments. The script checks the numerical envelopes
and rational identities, not the continuous or unbounded arguments.
Tower-sized quantities are handled by comparisons on exponents.
"""
from fractions import Fraction as F
from itertools import product


class Rejected(ValueError):
    pass


class Ledger:
    def __init__(self):
        self.checked = 0
        self.controls = 0

    def check(self, ok, name):
        if not ok:
            raise Rejected(name)
        self.checked += 1

    def reject(self, fun, expected):
        try:
            fun()
        except Rejected as e:
            self.check(str(e) == expected, "unexpected rejection " + str(e))
            self.controls += 1
        else:
            raise Rejected("accepted invalid control " + expected)


def dy(p):
    if abs(p) > 200000:
        raise ArithmeticError("compare exponents first")
    return F(1, 1 << p) if p >= 0 else F(1 << (-p))


def down(a):
    """Greatest dyadic power <= a, with a positive."""
    if a <= 0:
        raise ValueError("positive fraction required")
    k = a.denominator.bit_length()-a.numerator.bit_length()
    return dy(k+(dy(k)>a))


def det(a, b):
    return a[0]*b[1]-a[1]*b[0]


def add(a, b, t=1):
    return a[0]+t*b[0], a[1]+t*b[1]


def dot(a, b):
    return a[0]*b[0]+a[1]*b[1]


def square(a):
    return dot(a,a)


def connectors(t):
    # For k >= 16, the listed margins become easier as lambda decreases.
    f = dy(16)
    t.check(f**4-17*f**10 > f**4/2 > 81*f**5, "transverse determinant")
    t.check(1+2*f**-5 < f**-6 and f**4 < f**2/2, "intersection distance")
    t.check(4*9**2*4 < 2**12, "two polar integrals")
    t.check(9*2*18*16*F(22,7) < 2**15, "one line integral")
    t.check(2**12+2*2**15 < 2**20, "connector sum")

    # Check the inverse determinant for the angle pair and the two
    # intersection formulas on rational data with both orientations.
    samples = 0
    for a,b,c,d in product((-3,-1,1,3),repeat=4):
        u,v = (a,b),(c,d)
        if not det(u,v) or max(square(u),square(v))>16:
            continue
        for i,j in product(range(-2,3),repeat=2):
            y,z = (i*dy(13),j*dy(13)),(-j*dy(14),i*dy(14))
            p,q = add(u,y,-1),add(v,z,-1)
            delta = det(p,q)
            if delta == 0:
                raise Rejected("lost transverse example")
            w = add(y,p,det(add(z,y,-1),q)/delta)
            t.check(det(add(w,u,-1),p)==det(add(w,v,-1),q)==0,
                    "both line equations")
            t.check(square(w)<dy(14), "intersection remains local")
            A,B = add(w,u,-1),add(w,v,-1)
            def grad(g):
                return -g[1]/square(g),g[0]/square(g)
            t.check(det(grad(A),grad(B)) == det(A,B)/(square(A)*square(B)),
                    "angle density")
            samples += 1
    print(f"connector examples={samples}")


def middle(t, update=F(2,5)):
    f = dy(64)
    # The midpoint displacement error is at most 6*2^-12*r.
    t.check((F(9,20)+3*dy(12))/(F(1,2)-dy(12)) < F(92,100),
            "interpolation radius")
    t.check((F(1,2)+dy(12))/(F(1,2)-dy(12)) < 2 and
            F(92,100)+F(1,32)<1, "second endpoint")
    t.check(3*dy(12)-45*f > dy(12), "midpoint integral")
    t.check(dy(12)*dy(11)>dy(24), "height of midpoint bound")
    t.check(update>F(1,4) and (1/(4*update))**2<F(1,2),
            "contraction faster than radius")
    t.check(update < F(21,50) and F(21,50)+f**6<F(9,20),
            "nested disks")
    t.check(2*f*F(21,50)**2<update**2, "integrate over centres")
    for n in range(32,97):
        ratio = F(n,32)
        new = update*(1+ratio)
        t.check(new>=F(4,5) and new<=ratio and
                max(ratio/new,new)<=3, "radius ratio")
    t.check(10*f< F(3,4) and 24*dy(64)<F(1,2), "final overlap")


def local(t, k, skip=200, tau_power=512):
    f, L = dy(k), 1 << (64*k)
    q = skip*k
    t.check(4+(q << (48*k))<L, "grid depth")
    t.check(F(22,7)*4+2 < 32 and q>=16, "Radon singularity")
    # 4 lambda^12 + sqrt(32) 2^(-q/8) <= lambda^11.
    t.check(4*f**12+6*dy(q//8)<=f**11, "Radon loss")
    t.check(2*20*4==160 and 160*f**11 < f**5/128, "line lower bound")
    t.check(3*L+5*k+7 < tau_power*L, "positive line product")
    t.check(tau_power*L>26*k and 17*f**24+16*f**2<f,
            "bad square area")
    t.check(48*f**2 < f, "inscribed disk")
    t.check(4*f**2 < f/2 and 4*f**4 < f/2, "remote pair")
    # At each halving r >= 2^-6L and r'=lambda^12 r >=2^-7L.
    t.check(L+2+4*L<6*L and 6*L+12*k<7*L, "small radius")
    lhs_log_lower = -6*k-28*L-2
    rhs_log_upper = 50+4*k+18*L-tau_power*L
    t.check(lhs_log_lower>rhs_log_upper, "remote obstruction")
    t.check(25+18*L-tau_power*L < -2*k-14*L, "centre missing area")


def annulus(t, k, eps_power=1024):
    m, L = dy(k),1 << (3200*k)
    t.check(64*m*m < 3*m and m**32 < F(1,64), "annulus coverage")
    # An interval of cosines of width <=2m^4 has angle measure
    # at most 2*2*2*sqrt(2)m^2 <=16m^2.
    t.check(8**2*2 < 16**2 and 16*2*2 < 256, "strip area")
    t.check(256*m**2 < m/2 and 8*m**20 < F(1,8),
            "remote directions")
    t.check(m**32 <= m**20 and m**32*m**-12 == m**20,
            "rescaled radius")
    # After dividing by h^6 the introduced error is bounded by
    # 2^20 m^-8 epsilon, versus m^(6+128)/4 before absorption.
    t.check(20+8*k-eps_power*L < -134*k-3, "annulus error")
    t.check(eps_power*L>100*k and dy(35)*m**78 - m**100 > m**90,
            "third colour area")
    t.check(m**4*m**64 > m**90, "other two colours")
    t.check((m**50)**-64 == L, "local scale")
    t.check(eps_power*L - 80*k > 512*L, "rescaled line loss")


def binary(t, s=128, patch=64):
    D,p = dy(s),dy(4*s)
    phi_upper = D**128
    a = 4*(1<<128)*phi_upper
    c = D**8
    t.check(2*patch<=s and 12*dy(patch//2)<dy(20), "circle patch")
    row = 2*c/p+2*a+4*phi_upper/(p*c)+2*64*6*D**128/(p*c*c)
    t.check(row<dy(4), "label prediction")
    # M=log_2(1/phi). Only M, not phi, is instantiated.
    M = (1<<100)*s*s
    t.check(M>128*s and (1<<61)*(2048*s+22)**2 < M//2,
            "odd return")
    t.check((4 << (2048*s+5)) < 1 << (4096*s-1),
            "alternative odd return")
    t.check(1+max(130,4*s)+4 < M//2, "sum along odd chain")
    t.check(8*D**(1024-4)<dy(4), "endpoint strips")
    t.check(2*dy(4)+dy(4)+dy(4)<1, "union bound")
    # At q=(0,0,1), y'=(2ab,0,a^2-b^2)/(a^2+b^2), the second
    # coordinates of the roots on N(q) have opposite signs.
    for num,den in ((1,5),(2,7),(1,2),(1,1),(5,3)):
        x = F(num,2*den)
        z = F(1,2)
        u,v = F(2*den*num,den**2+num**2),F(den**2-num**2,den**2+num**2)
        t.check(u*u+v*v==1 and u*x+v*z==z and 1-x*x-z*z>0,
                "two transverse roots")


def stereographic(t):
    # Normal n proportional to (e,t), signed height proportional to t.
    tested = 0
    for i in range(-6,7):
        e = (F(25-i*i,25+i*i),F(10*i,25+i*i))
        for j,k in product(range(-10,11), repeat=2):
            X = F(j,3),F(k,3)
            z = square(X)
            if z>16:
                continue
            V = 2*X[0]/(1+z), 2*X[1]/(1+z)
            g = (z-1)/(1+z)
            p = dot(e,X)
            t.check(square(V)+g*g==1 and dot(V,e)+p*g==p,
                    "circle through pole")
            t.check(square(e)==1 and p*p<=16, "line offsets")
            tested+=1
    t.check(4*17**2 < (1<<11) and F(22,7)*17<64,
            "area and arclength density")
    t.check(17**3<128**2 and 2*4*2**7*2**18<=2**28,
            "axis integration")
    t.check(2*2**28 < 2**50, "equator allowance")
    print(f"stereographic examples={tested}")


def clean(t, core_depth=40):
    # Choose upper envelopes epsilon<=D^100 and r<=epsilon^100.
    # After removing the common mass, all errors get smaller for
    # smaller parameters with these inequalities retained.
    D = dy(128)
    eps = D**100
    t.check(64*eps**6 /D**2 < D/8, "mixed area")
    t.check(F(3,4)*2**2 > F(1,4)**2 and F(1,4)<1, "cap in cell")
    t.check((dy(2*(core_depth+1)+2)-eps**2)/8>dy(90),
            "central mass")
    t.check(12*eps**31<dy(41), "fine boundary")
    t.check(dy(90)/24>D, "sufficient poles")
    t.check(6*dy(10)+F(1,16)<F(1,4) and 16*F(22,7)<64, "arc length")
    t.check(3*dy(10)<F(1,100) and (F(51,100))**2 < F(3,4), "height speed")
    # Missing mass upper bound, divided by 2^-32 epsilon r^2.
    # Use r<=epsilon<=D.
    t.check(2**41*eps + 2**44*eps + 2**39*eps<1,
            "clean cap deficit")
    t.check(8*dy(39)<dy(16) and F(1,16)+dy(30)<2,
            "annulus height conversion")
    t.check(dy(91)*D > dy(10)*D**128,
            "abundance on central annulus")
    # For V>=128, D,epsilon,r>=2^-V, h=r/1024, xi=2^(-128V).
    V0=128
    t.check(1024-128-1>128 and 51-128*V0 < -150-10*V0,
            "equatorial cut and averaging")
    t.check((1<<11)*dy(12)<1, "projected deficit")


def trial(t, factor_bits=6):
    t.check(50<=2**factor_bits, "majority inflation")
    t.check(21*dy(20)<1 and 14<32, "simultaneous approximation")
    t.check(40*2*dy(200)<dy(1), "fixed depth error")
    t.check(3*dy(2)<1, "triangle correction")
    t.check(53000*109<100*2**16 and 664+16==680,
            "quaternion exponent")
    t.check(800+4*9690==39560 and 39560>16446>680,
            "constant thresholds absorbed")
    t.check(784+16==800 and 784+5==789,
            "two spatial exponents")


def annuli(t):
    # Test the closed annulus recurrence against CH (32)-(33)
    # and (63)-(64) for nontrivial dyadic and non-dyadic inputs.
    tested = 0
    for start,eta,T,omega,den,n in product((2,64,500),(F(1,41),dy(32)),
            (F(3,7),dy(120)),(F(3,17),dy(53)),(2,23),(1,2,9,65)):
        B,rad2,ell,lam = F(3,11),F(4,19),dy(den),F(7,17)
        A = dy(start)
        const = min(B/8,rad2/32,dy(120)*omega*ell**10,
                    dy(12+14+3+4)*T*T)
        linear = dy(5+12+3+4)*T
        C0,C1 = down(dy(16)*const),down(dy(16)*min(1,linear))
        first = min(C0,A*C1)
        prior = 1
        for j in range(1,n+2):
            Ap=min(A/32,dy(14)*T)
            H=dy(12)*Ap*T
            delta=min(H/8,rad2/2)
            a=min(B/8,delta/16,dy(120)*omega*ell**10)
            beta=dy(120)*min(lam**2,lam*ell**3,delta*lam,
                             eta*T*delta*H**4/4)
            t.check(a == min(const,linear*A), "linear radius")
            t.check(beta<=prior, "monotonicity of beta")
            prior=beta
            A=down(dy(16)*min(A,a))
            t.check(A == C1**(j-1)*first, "closed annulus recurrence")
        tested+=1
    print(f"annulus recurrences={tested}")


def counts(t, entry=31):
    t.check(18*(1<<16) < (1<<24), "block power")
    # For X>=E3(128), 2^(18*2^16) log X < X. Even log X
    # exceeds twice the log of the first factor.
    t.check(2*18*(1<<16) < 1<<128, "fixed blocks")
    t.check((6400<<100)*128**2+32 < 1<<127 and 6400<1<<13,
            "quantitative depth scalar")
    cost = 5+sum((6,1,3,1,2,6,1))
    t.check(cost<entry, "entry domination")
    t.check(2*6+4*2+20<64, "single trial")
    # E_i(t+1) >= E_i(t)^2 for i>=2. The following checks use
    # this inequality or, for the first superquadratic step,
    # E_3(281) >= E_3(280)^4. Check on W or Z >= 2^128.
    R=1<<128
    t.check((6400<<100)*(R+6)**2<R**4 and 8192*R<R**2 and
            6*R+2*R<R**2, "list depths")
    t.check((1<<20)*(16*(100+1024*R)+R+256)<R**2,
            "first exponent")
    t.check(1+20+7+3*R < 8*R and 90+8*R+3*R<16*R,
            "first mask")
    t.check(10*(16*R+3)<161*R and
            2*(161*R+13)+2+R < 1024*R and
            2*1024*R+3 < (1<<20)*R, "intermediate depth")
    t.check(64*R+64+entry<R**2 and 300>284, "tower height")
    print(f"entry increases={cost} list bound=E7(284) height bound=E7(300)")


def run():
    t=Ledger()
    connectors(t)
    middle(t)
    for k in (64,65,80,127,128):
        local(t,k)
        annulus(t,k)
    for s in (128,129,256):
        binary(t,s)
    stereographic(t)
    clean(t)
    trial(t)
    annuli(t)
    counts(t)
    t.reject(lambda: middle(t,F(1,4)), "contraction faster than radius")
    t.reject(lambda: middle(t,F(9,20)), "nested disks")
    t.reject(lambda: local(t,64,64), "Radon loss")
    t.reject(lambda: local(t,64,200,32), "remote obstruction")
    t.reject(lambda: annulus(t,64,512), "rescaled line loss")
    t.reject(lambda: binary(t,128,32), "circle patch")
    t.reject(lambda: clean(t,45), "central mass")
    t.reject(lambda: trial(t,5), "majority inflation")
    t.reject(lambda: counts(t,24), "entry domination")
    print(f"PASS checks={t.checked} negative-controls={t.controls}")


if __name__ == "__main__":
    run()
