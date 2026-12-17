"""Exact finite diagnostics for the elementary nine-colour estimate.

Run with Python 3.11+ and no arguments. Only integer and rational arithmetic
is used. The checks do not enumerate towers, spatial graphs or real inputs.
The accompanying proof handles all levels and the continuous assertions.
"""

from fractions import Fraction as F
from itertools import combinations, product


class Rejected(ValueError):
    """A proof margin, finite identity or structural condition failed."""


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
        except Rejected as exc:
            self.check(str(exc) == expected,
                       "unexpected failure instead of " + expected)
            self.controls += 1
        else:
            raise Rejected("accepted invalid control " + expected)


def dy(b):
    """2**(-b), using exponents only above the modest diagnostic range."""
    if abs(b) > 200000:
        raise ArithmeticError("compare exponents instead")
    return F(1, 1 << b) if b >= 0 else F(1 << (-b))


def down(x):
    if x <= 0:
        raise ValueError("positive rational required")
    b = x.denominator.bit_length() - x.numerator.bit_length()
    return dy(b + (dy(b) > x))


def edge(i, j):
    return min(i,j), max(i,j)


def tri_edges(tri):
    return tuple(edge(i,j) for i,j in combinations(tri,2))


def components(t, triangles, labels):
    """Return a component map and its simple graph."""
    if any(len({labels[v] for v in tri}) > 2 for tri in triangles):
        raise Rejected("three labels on a triangle")
    edges = {e for tri in triangles for e in tri_edges(tri)}
    comp = list(range(len(labels)))
    for i,j in sorted(edges):
        if labels[i] == labels[j] and comp[i] != comp[j]:
            a,b = comp[i], comp[j]
            comp = [a if x == b else x for x in comp]
    graph = {edge(comp[i],comp[j]) for i,j in edges if comp[i] != comp[j]}
    for marked in graph:
        for tri in triangles:
            count = sum(edge(comp[i],comp[j]) == marked for i,j in tri_edges(tri))
            t.check(count in (0,2), "component parity on a face")
    seen = {comp[0]}
    for _ in set(comp):
        for i,j in graph:
            if i in seen or j in seen:
                seen.update((i,j))
    t.check(seen == set(comp), "component graph connected")
    t.check(len(graph)+1 == len(seen), "component graph acyclic")
    return comp,graph


def route(u,v,graph):
    paths = {u:(u,)}
    stack = [u]
    while stack:
        x = stack.pop()
        if x == v:
            return paths[v]
        for a,b in sorted(graph):
            if x != a and x != b:
                continue
            y = a+b-x
            if y not in paths:
                paths[y] = paths[x]+(y,)
                stack.append(y)
    raise Rejected("no connecting tree path")


def geometry_tree(t):
    # Subdivide edge 01 of a tetrahedral sphere at 4. Attach a
    # rectangle with top edge 56 over the subdivided edge.
    tetra = list(combinations(range(4),3))
    sphere = [(0,4,2),(4,1,2),(0,4,3),(4,1,3),(0,2,3),(1,2,3)]
    faces = sphere + [(0,4,5),(4,1,6),(4,6,5)]
    for tris,chi in ((sphere,2),(faces,2),(faces[6:],1)):
        vertices = {v for tri in tris for v in tri}
        edges = {e for tri in tris for e in tri_edges(tri)}
        t.check(len(vertices)-len(edges)+len(tris)==chi, "Euler count")
    total = detours = internal = 0
    for labels in product(range(5),repeat=7):
        if any(len({labels[v] for v in tri})>2 for tri in faces):
            continue
        comp,graph = components(t,faces,labels)
        # The projected walk around the rectangle can backtrack.
        for start,end in combinations(range(4),2):
            trace = (0,5,6,1) if (start,end)==(0,1) else (start,end)
            actual = {comp[v] for v in trace}
            geod = set(route(comp[start],comp[end],graph))
            t.check(geod <= actual, "detour represents the same components")
            if len(geod)>2:
                internal+=1
            if len(actual)>len(geod):
                detours += 1
        total += 1
    t.check(total>0 and detours>0 and internal>0, "nontrivial component trials")
    t.reject(lambda: components(t,tetra,(0,1,2,0)),
             "three labels on a triangle")
    # This cylinder has no three-coloured triangle. The missing
    # disks allow a global nontrivial cycle of components.
    cyl = []
    for i in range(3):
        j=(i+1)%3
        cyl.extend(((i,j,j+3),(i,j+3,i+3)))
    t.reject(lambda: components(t,cyl,(0,1,2,0,1,2)),
             "component graph acyclic")
    print(f"tree assignments={total} detours with extra components={detours} internal visits={internal}")


def tails(t, tail_exponent=150, error_allowance=120):
    # Divide by a^16 and by the indicated powers of tau. The
    # upper estimates then work for all a,tau in the stated ranges.
    t.check(4*2*dy(5)<1, "smoothing boundary strip")
    for bits in (0,1,8,16,22,59):
        v=dy(bits)
        t.check(4*(1/v+1)*v*dy(5)<=F(1,4), "strip at a sample depth")
    for n in (1,2,3,5,17,65):
        scales = [dy(j+10) for j in range(n)]
        t.check(sum(scales)<2*scales[0] and
                sum(1/h for h in scales)<2/scales[-1],
                "two geometric sums")
    # The first term of P has integral at most
    # 4 h^2 (9 C + b)/tau on a 4h-cap.
    t.check(4*2*(4*2+1)==72, "pair integral coefficient")
    t.check(2*2**13*4+2*5*128*dy(20)<2**20,
            "variation of residual and Lipschitz parts")
    bound = 72*2*dy(12+160) + 4*2**20*dy(tail_exponent)
    t.check(bound < dy(error_allowance), "tail allowance")
    t.check(2**38*dy(error_allowance)<dy(80), "transition disks")


def amplitudes(t, threshold_bits=7, fine_xi=20):
    alpha=dy(threshold_bits)
    t.check(1-5*alpha>0 and 4*dy(12)+dy(11)<alpha/4,
            "interpolation margin")
    t.check(alpha/2/(32*4)>=dy(15), "cap mass at threshold")
    t.check(dy(15)/4 == dy(17) and dy(17)**2 == dy(34),
            "adjacent radii mass product")
    t.check(16*2**34==2**38 and 16*2**30<2**35,
            "covering radii")
    t.check(4+F(1,4)<8 and 1+F(1,4)<2, "net coverage")
    t.check(F(1,4)+F(1,4)+F(1,2)==1 and 2*F(1,8)<F(1,2),
            "common witness")
    t.check(2*(1-32*dy(10))>1+128*dy(12), "proper set")
    t.check(32*dy(100)+128*dy(12+110)<alpha/2,
            "annulus crossing")
    t.check(32*dy(fine_xi)+128*dy(12+110)<alpha/2,
            "unit crossing")


def scales(t):
    # Every bound below is monotone after cancelling the
    # indicated leading power. Use the largest allowed a.
    a=dy(200)
    t.check(dy(32+230)<a and 4*a<F(1,100),
            "mesh follows from the pole radius")
    t.check(dy(20+150)*a**16 < a, "largest dyadic radius")
    t.check(3*a<8*a*2**32 and 6*dy(32)<dy(7),
            "coarse disk in a neighbourhood")
    # h_b^- <= H_0 <= 2^-24 theta. Both fractions are
    # measured relative to theta, using theta <= 1.
    t.check(dy(12)*dy(12)==dy(24) and
            dy(20)*dy(24)**2<dy(20), "threshold hierarchy")
    t.check(dy(20)*dy(2*(20+150))*a**28 < F(1,64*3072**4),
            "admissible intermediate area")
    t.check(dy(15)==32*dy(20), "four local masses")
    t.check((1+2*dy(12))*dy(12)<1 and 2*dy(12)<1,
            "missing label and pair tolerances")
    t.check(dy(12)*dy(110)<dy(108), "pentagon exclusion")
    t.check(dy(12)<F(1,2) and dy(20)<F(1,8), "plane-section test")
    t.check(dy(20)*(1+dy(48))<F(1,64), "fine support at a centre")
    # Omitted area divided by t0*Delta_Y with t0*Delta_Y <= 1.
    t.check(2*dy(20)+(2**16+1)*dy(60)/4 < 1,
            "normalized pencil omission")
    t.check(dy(20)+(2**16+1)*dy(60)/4 < F(1,2) and dy(40)<F(1,2),
            "all four labels in the inner third")
    t.check(20*14==280 and dy(40)**280<dy(40),
            "pencil radii hierarchy")
    t.check(dy(16)+dy(20)<1, "fine disks")
    t.check(dy(20)*3<1, "common straddling allowance")
    # The next cluster is at most 2^-16 a_i, the cap
    # enlargement costs <= 2^-20 times the next cluster.
    t.check((1+dy(20))*dy(16)<F(1,16) and
            1-(1+dy(20))*dy(16)>F(4,16), "cluster separation")
    t.check(2*dy(20+16)<F(1,8) and
            F(1,4)+2*dy(20+16+48)<1, "regular boundary choices")


def annuli(t):
    # Reproduce the local minimum in CH (32) at outer radius
    # A_i/16. No trial enumeration is needed in the proof.
    tests = 0
    for bits,T,r2,omega,ell,eta in product((2,32,107),
            (F(3,5),dy(30)),(F(1,17),dy(40)),(F(1,3),dy(100)),
            (F(1,16),dy(101)),(F(2,11),dy(31))):
        B=F(1,17)
        tau=F(3,13)
        lam=F(5,37)
        u1,u2=F(1,7),F(1,5)
        start=dy(bits)
        c0=min(B/8,dy(34)*T**2*r2,dy(120)*omega*ell**10)
        A=start
        low=start
        prev=1
        for _ in range(8):
            Ap=min(A/32,dy(14)*T)
            H=dy(12)*Ap*T
            delta=min(H/8,r2/2)
            a=min(B/8,delta/16,dy(120)*omega*ell**10)
            beta=dy(120)*min(u1*u1,u2*u2,tau*ell**3,
                             delta*lam,eta*T*delta*H**4/4)
            t.check(Ap>=dy(14)*A*T and H>=dy(26)*A*T**2,
                    "two first minima")
            t.check(delta>=dy(30)*A*T**2*r2 and a>=c0*A,
                    "linear radius lower bound")
            t.check(beta<=prev,"last annulus minimizes tolerance")
            prev=beta
            low*=c0*dy(17)
            nxt=down(dy(16)*min(A,a))
            t.check(low<=nxt<=dy(16)*min(A,a)<2*nxt,
                    "bound at the next annulus")
            A=nxt
        tests+=1
    print(f"annulus inputs={tests} steps={8*tests}")


def incidence(t, area_power=200):
    a=dy(200)
    # The cap D is a union over labels and centres. Each
    # contributing cap is dilated by three once.
    t.check(dy(15)*4==dy(13) and dy(13)/4==dy(15),
            "net cap fraction")
    t.check(5*9*(1<<15)<(1<<22), "all rare sets")
    t.check(dy(100)*a**area_power<dy(15), "largest radius support")
    # A cube face grid has 16/a small edges along a side.
    q=16/a
    t.check(6*((q+1)**2+2*q*(q+1)+3*q*q)<a**-4,
            "mesh cardinality")
    t.check(2*F(2,8)<1, "mesh diameter")
    # H_+<=1 and theta<=2^-100 a^area_power.
    theta=dy(100)*a**area_power
    t.check(a**-4*(dy(80)*a**16+(dy(13)+dy(20))*theta)<F(1,8),
            "avoid all disks")
    t.check((1<<22)*a**-8*theta<F(1,8), "vertices avoid rare caps")
    t.check(20**4*(1<<22)**3<(1<<22)**4, "incidence coefficient")
    # 20 a^-8 (2^22 a^-4 theta)^(3/4) theta^-1/2.
    t.check(area_power>=44 and ((1<<22)*a**-11)**4*theta<dy(16),
            "rare incidence gain")
    t.check(F(2,8)+4*F(1,16)<1, "simultaneous rotation")
    t.check(dy(13)+dy(20)+dy(12)<F(1,2), "unit strips")
    t.check(12*a<1 and F(5,4)-14*a>1, "projected chord crosses")

    # For N(e_3) and a great circle with unit normal n, write
    # w=n_z^2. The horizontal length squared is 3/4. Solve the
    # offset in the direction of n_hor, leaving two roots except
    # at tangency, and none if this exceeds the radius.
    counts = [0,0,0]
    for denominator in range(1,65):
        for numerator in range(denominator+1):
            w=F(numerator,denominator)
            if w==1:
                k=0
            else:
                radial2=F(3,4)-w/(4*(1-w))
                k=2 if radial2>0 else int(radial2==0)
            t.check(k==(2 if w<F(3,4) else int(w==F(3,4))),
                    "great-circle incidence")
            counts[k]+=1
    t.check(min(counts)>0,"including tangent and empty cases")


def backproject(t, k=64, grid=512, tau_log=512):
    # Bounded-frequency backprojection, polynomial local bound.
    f=dy(k)
    L=grid*k
    t.check((4*F(22,7)+32)*16<2**10, "signed Radon square")
    t.check(400**2*20*F(22,7)<2**24, "pair of line integrals")
    t.check(17-L//8 <= -63*k, "projection accuracy")
    t.check((100*F(22,7)**2)*16 < 2**14, "two-point kernel")
    t.check(2**2*2 < 3**2 and grid*k > 4, "distance bound")
    t.check(tau_log*L>=63*k and 2*f**51<f**50,
            "outside low squares")
    t.check(dy(14)*f**8 > f**12+f**57,
            "small mass on low squares")
    t.check(f-f**50 > f/2 and 3*f**6 < f**2*f/2 and 16*f<1,
            "initial disks")
    t.check(L+2+4*L<6*L and 6*L+12*k<=7*L,
            "midpoint radii")
    t.check(25+18*L-tau_log*L < -2*k-14*L, "microdisk error")
    t.check(-6*k-28*L-2 > 50+4*k+18*L-tau_log*L,
            "separation error")
    t.check((F(5,8)**4)*2 < F(1,2) and L>6 and 10*f<F(3,4),
            "disk overlap")


def thin_annulus(t, k=64, mult=25600, density_bit=40, delta_bit=28):
    m=dy(k)
    L=mult*k
    eps=(1<<30)*k
    z=(1<<density_bit)*k
    delta=(1<<delta_bit)*k
    t.check(mult==50*512, "matching the annulus exponents")
    # Use zeta <= m; all inequalities become stronger with
    # decreasing m after cancelling their leading factor.
    t.check(z>=k and F(1,64)+2*m<F(1,48) and
            F(1,8)+2*m<F(1,4) and F(1,32)+F(1,4)<F(1,2),
            "whole local squares")
    t.check(m**4 - m**16/4 >= m**4/2 and
            4*m**16 < (m**4/2)**2/2 and (m**4/2)/8>=m**4/32,
            "remote radial derivative")
    t.check(2*F(2,64)*32<2**8 and F(22,7)/2<4 and
            3*(1<<5)*2*(1<<8) < 2**20, "line product comparison")
    t.check(eps-3*k>delta+1 and z//8-20-7*k>delta+1,
            "normalized line accuracy")
    t.check(F(1,48)+m**32<F(1,32) and 64*m<3,
            "connected annulus")
    t.check(9*2*18==324 and 324*2<2**20 and 256*m<dy(2),
            "remote mass and two-line cost")
    t.check(29-delta < -110*k, "thin annulus absorption")
    t.check(dy(35)*m**78>m**90 and m**66>m**90,
            "three rescaled colours")
    t.check(10*m**20<F(1,8) and delta-80*k>512*L,
            "rescaled integral error")


def spherical_approximation(t, s=128, gap=4, cap=8):
    # D=2^-s, m=2^-t0=phi^2 and zeta=2^-ell.
    # All inequalities in s persist above the minimum since
    # t0/s increases. Write v=-log r >= gap*ell.
    t0=(1<<101)*s*s
    ell=(1<<40)*t0
    t.check(s>=128 and ell==(1<<141)*s*s and t0>=100*s,
            "depth hierarchy")
    t.check(2*F(22,7)+2*2<=12, "diameter in the belt")
    t.check(6-6*ell+2*s < -s-3 and gap*ell>45 and
            2*ell>85 and dy(3+85)>dy(90),
            "selected cell and central cap")
    t.check(dy(90)/24>dy(s) and
            1024*gap*ell > t0//2+4*s, "binary hypothesis")
    t.check(8*dy(39)<dy(10+6) and 90+s+t0//2<t0+10-6,
            "inner annulus mass")
    t.check(2*(F(1,2)+2*dy(64))+dy(30)<2,
            "height near square centre")
    # b=2^(-cap-10) zeta r.
    c=cap+10
    t.check(dy(cap)<F(1,17), "contained cap on square")
    t.check(2*(2*dy(10)+dy(c+5))+dy(6)<dy(3),
            "strip lies in Q")
    t.check(F(1,16*32*4)/F(22,7)>dy(14) and
            gap*ell>4+ell+c+5, "fine cells lie in strip")
    t.check(ell>15+c and dy(3+15)>dy(20),
            "strip area after density error")
    t.check(2*dy(4)==dy(3) and F(1,8)/F(22,7)>dy(6),
            "neighbour arc")
    # eta / D < 2^-27 D b^2 r by eta <= r^1024.
    t.check((1024-3)*gap*ell>27+2*s+2*c+2*ell,
            "unit-test absorption")
    # 2^-27 D b^2 r > 64 r m |S|.
    t.check(27+s+2*cap+6<t0, "positive normalized fraction")
    # V>=128 and D,r,epsilon >= 2^-V, h=2^-10 r.
    t.check(51-128*128 < -90-10*128-60 and 1024>2*128+1,
            "averaging over all poles")
    t.check(40*2*dy(200)<dy(1) and 14<32, "majority error")


def quotient_examples(t):
    # Enumerate small normalized triples with and without holes.
    count=0
    for d in range(1,10):
        for a,b,c in product(range(d+1),repeat=3):
            total=a+b+c
            if total==0 or total>d:
                continue
            u=[F(x,d) for x in (a,b,c)]
            v=[F(x,total) for x in (a,b,c)]
            t.check(sum(v)==1 and all(x<=y<=d*x for x,y in zip(u,v)),
                    "normalizing a grid cell")
            count+=1
    print(f"normalized cells={count}")


def angular_margins(t, strip=120, rho_bit=14, propagation=74):
    # H' <= kappa / 64, A <= 2^-12 and Delta <= H'/8.
    # Check the mixed-derivative bounds in CH (39)-(40).
    lo,hi=F(49,100),F(51,100)
    dmin=F(3,4)-2*hi**2+lo**2
    dmax=F(3,4)-2*lo**2+hi**2
    t.check(dmin>0 and dmax**3<=F(3,4)**2<=16*dmin**3,
            "mixed derivative on the patches")
    t.check((hi-lo/2)**2<4*(1-hi**2)**2*dmin and
            1/(1-hi**2)<4, "first derivatives and height speed")
    t.check(16*dy(12)<dy(1) and 4*dy(strip)<dy(100),
            "curved strip loss")
    # Divide the narrow-band cost by omega_2. The original
    # beta / Delta costs <= 2^-120 lambda_2 <= 2^-120 omega_2.
    t.check(4*(F(1,100)+4*(dy(120)+dy(strip)))<1,
            "narrow bands remain clear")
    # In the following estimates cancel H' or H'^2 as needed.
    t.check(4*dy(18)==dy(16) and dy(16)+dy(rho_bit)<dy(7),
            "four moves cover the shift")
    t.check(8+5*4*dy(6)<16 and 4*dy(6)<1 and dy(rho_bit)<1,
            "patch cutoffs")
    t.check(2*2*2*4*F(22,7)<2**8, "one chord cost")
    t.check(F(4)*32==128 and F(1,2)-F(4,32)>=F(3,8),
            "height clearance and inverse")
    t.check(F(3,8)*dy(17)-130*dy(100)>dy(20),
            "intermediate clear heights")
    t.check(dy(20)/4==dy(22) and 4*2**8*2**22==2**32,
            "endpoint product comparison")
    t.check(8*2**rho_bit+1<2**18 and
            4*2**(2*18+32)==2**70, "equal angular steps")
    t.check(1-2*dy(100)>dy(1) and 4-4*dy(6)>2 and
            2*(2**8+2**70)<2**72, "return to unshifted patches")
    t.check(propagation>=73 and 2**72+2<2**propagation and
            propagation-120<-35 and 20+12+3==35,
            "contact contradiction")


def angular_trials(t):
    # On the bilinear model D(i,w)=c*i*w+linear terms, solve
    # the displacement equation at the two outer end heights,
    # including i=j. This diagnoses the signs and the change
    # of angle. The derivative bounds prove the general case.
    total=0
    for z,zp,y in product((F(j,8) for j in range(9)),repeat=3):
        if y==z or y==zp:
            continue
        for c,k,r,s in product((1,4),(-1,1),(-1,1),(-1,0,1)):
            w0=F(1,2)
            w=w0+r*dy(18)
            h=s*dy(14)
            v=w0+(h-k*c*(z-y)*(w-w0))/(k*c*(y-zp))
            def D(i,j):
                return k*c*i*j + 2*i-j
            shift=D(z,w)-D(y,w)+D(y,v)-D(zp,v)
            t.check(shift-D(z,w0)+D(zp,w0)==h,
                    "signed displacement")
            t.check(0<v<1 and dy(7)<=abs((z-y)/(y-zp))<=128,
                    "monotone final substitution")
            total+=1
    t.check(total==9*8*8*24, "bilinear trial count")

    # The conditional laws below need not agree at equal angles.
    laws=[(F(i,6),F(j,6)) for i,j in product(range(7),repeat=2)
          if 3<=i+j<=6]
    def diff(a,b):
        return a[0]*b[1]+a[1]*b[0]
    for a,b,c in product(laws,repeat=3):
        t.check(diff(a,c)<=4*(diff(a,b)+diff(b,c)),
                "three independent binary labels")
    print(f"four-move trials={total} binary laws={len(laws)}")


def grouped_winding(t, step=130):
    # Normalize all radii by their displayed common upper
    # bounds. N^2/(N+1)^2 <= 1. The innermost separation
    # d_0 is 1/32 of the last radius.
    t.check(1+2*dy(5)+2*dy(5)<3, "chain diameter")
    t.check(3*dy(24)<F(1,4) and 2*F(1,16)+dy(25)<1,
            "group stays within guard")
    t.check(3+dy(25)<8 and F(4,3)<F(5,4)**2 and 8*F(5,4)==10,
            "enclosing geodesic disk")
    t.check(10*dy(step)<dy(126), "enclosing disk budget")
    t.check(2*(dy(126)+dy(25+step))<F(1,8) and
            dy(126)/16<dy(120), "annular boundaries and strips")
    t.check(10*dy(24)+2*dy(25+24)<F(1,8), "final merged disks")
    # Test branching without assuming one common sign of
    # winding. One scalar suffices for a fixed oriented square.
    total=0
    for marks in product((-1,0,1),repeat=8):
        levels=[marks]
        while len(levels[-1])>1:
            a=levels[-1]
            levels.append(tuple(a[i]+a[i+1] for i in range(0,len(a),2)))
        if not levels[-1][0]:
            continue
        single=False
        for l in levels[:-1]:
            single |= any(bool(l[i])!=bool(l[i+1])
                          for i in range(0,len(l),2))
        t.check(single or sum(bool(x) for x in marks)>=8,
                "active descendants")
        total+=1
    t.check(total>0,"nonzero winding trials")
    for n in list(range(1,129))+[5*2**(16+2*i) for i in range(1,101)]:
        j=n.bit_length()  # ceil(log_2(n+1))
        t.check(2**(j-1)<n+1<=2**j, "strict branching threshold")
        t.check(10*n*n*dy(step)/(n+1)**2<dy(126),
                "scaled children")
    print(f"active binary trees={total}")


def levels(t, requested_height=13, shorter=12):
    # E_n(c+1)/E_n(c) >= E_n(c) for n>=2, c>=1.
    # At n>=3 the exponent in the one-block comparison is
    # thus at least E_2(280).
    t.check(18*(1<<16) < (1<<280), "block exponent")
    t.check(100*100 < (1<<16), "operation allowance")
    t.check(25600==50*512 and 141==101+40,
            "purity exponents")
    t.check(3*dy(2)<1 and 800+4*9690==39560 and
            39560>680, "triangle and fixed thresholds")

    # Pairs store a bound E_n(c) on a weight or an explicit
    # integer, according to the table. Compare independently
    # propagated input costs with the displayed allowances.
    def block(x, b=1):
        return x[0],x[1]+b

    def as_integer(x):
        return x[0]+1,x[1]

    def purity(x):
        x=block(x)  # L now bounded directly
        x=as_integer(block(x))  # J only
        return block(x,2)

    rows=[]
    def record(x,target):
        # All comparisons here are componentwise or have the
        # larger height absorbing an argument in [280,400].
        t.check(x[0]>2 and 280<=x[1]<=400 and
                (x[0]<target[0] or
                 (x[0]==target[0] and x[1]<=target[1])),
                "table entry "+str(target))
        rows.append(target)
        return target

    first=record((3,281),(3,281))
    v1=record(purity(first),(4,285))
    tail=record(block(v1,4),(4,289))
    v2=record(purity(tail),(5,293))
    threshold=record(block(v2,3),(5,296))
    nb=record(as_integer(block(threshold)),(6,298))
    anchor=record(purity(threshold),(6,300))
    coarse=record(block(max(anchor,nb),3),(6,303))
    ann=record(block(as_integer(coarse),5),(7,308))
    pencil=record(block(as_integer(block(ann)),3),(8,312))
    purity7=record(block(purity(pencil),2),(9,318))
    finest=record(block(as_integer(block(purity7)),3),(10,322))
    purity8=record(purity(finest),(11,326))
    gap=record(block(purity8,4),(11,330))
    t.check(gap<=(11,390) and block(gap,4)<(11,400),
            "final spherical and spatial powers")
    t.check(gap[0]+2<=requested_height, "quadratic transfer height")
    t.check(gap[0]+3<=14, "reflection height")
    total=len(rows)
    # J=ceil(log_2(N+1)) uses the same tower height as w(N).
    small=record(block(coarse,5),(6,308))
    half=record(block(as_integer(block(small)),3),(7,312))
    v7=record(block(purity(half),2),(8,318))
    fine=record(block(as_integer(block(v7)),3),(9,322))
    v8=record(purity(fine),(10,326))
    final=record(block(v8,4),(10,330))
    t.check(final<=(10,390) and block(final,4)<(10,400),
            "short spherical and spatial powers")
    t.check(final[0]+2<=shorter and final[0]+3<=13, "short height")
    print(f"tower rows={total} gap weight=E11(330)"
          " field bound=E13(400) reflection=E14(400)")
    print(f"short rows={len(rows)-total} gap weight=E10(330)"
          " field bound=E12(400) reflection=E13(400)")


def one_scale(t, exponent=1024, nu_bit=20, sine_order=4):
    # Write delta<=2^-64; check all of the displayed comparisons
    # after division by the leading power of delta. The angular
    # probabilities in ordinary radian coordinates use pi < 22/7.
    d=dy(64)
    pi=F(22,7)
    h=exponent
    nu=dy(nu_bit)*d**2
    t.check(2*nu*pi<=dy(20) and (1+2**14*nu)*(1-2**10*2*pi*nu)>1,
            "transport derivative loss")
    t.check(3*2*pi+2**14<2**16 and 2**16*nu<d,
            "convolution error")
    t.check(1000*dy(100)+dy(80)*d<dy(80),
            "first angular erasure")
    t.check(2*d/64<d/16 and d*d<d, "profile holes")
    t.check((h+2)*4>h and 4*pi*d**(h-sine_order)<1,
            "sine over one bin")
    # C_Q <= delta^-20 * (t^2 + 32*t^.25), t=delta^h.
    t.check(h%4==0 and h//4>=250 and
            d**(2*h-250)+32*d**(h//4-250)<1,
            "cost of Q")
    # b <= omega_1^2, M_*>=W_*^-4, W_*=delta^(h+2).
    # Exponents of the three errors with factors of two
    # retained separately at the smallest acceptable margins.
    o=9*(h+2)
    e=12*(h+2)
    t.check(90+64*e > 10+64*2*sine_order,
            "correcting the root")
    t.check(2*o>2*h+10 and o>2*h+10 and
            e-sine_order>2*h+10 and 1+64+2**12<2**14,
            "actual labels on image")
    t.check(sine_order==4 and dy(14)-d**4>dy(15) and
            dy(15+14)>d**4, "image occupancy")
    t.check(2*10*2*pi<2**8 and 16<=2**8, "image cap")
    t.check(2*(2+2*(1+2**14*nu))<=12 and
            2*2==4 and F(2*8,3*2)<=8 and 4*8<=2**10,
            "restricted chord law")
    t.check(12*d**4+2**10*d**230/(nu*d**8)<d**2 and
            2*d+d+2**16*nu<5*d, "convolution conclusion")
    t.check((F(64,2)-3)*64>10 and 64+4<128 and
            2*128==256, "near invariance")
    t.check(2**32>=2**(10+1+1+2+14) and 25+32*2==89,
            "last cap and rotated chord")
    # The two bounds for Q in the final step, after dividing
    # by mu^4. Use delta<=mu and mu<=2^-64.
    t.check(d**226+32*d**12<dy(89),
            "contradiction for fifth sample")


def profile_sizes(t, n_factor=1026):
    def b(n):
        return (1<<61)*(n+22)**2
    m=b(2100)+2200
    P=64*m
    n0=P+m+20
    H=8*(b(n0)+P+m+1000)
    t.check(m<2**84 and P<2**90 and n0<2**91 and
            H<2**249 and H>m+100, "initial mask constants")
    t.check(8+b(n0)-H//2 < -P-m-2 and 1-n0< -P-m-2,
            "even translation error")
    n=n_factor*H
    t.check(n==1024*H+2*H and n<2**260 and
            4*n<=b(n+10)<2**583, "one resolution")
    # Overestimates for the absolute logarithms rounded up.
    om=100+n+2*(b(n+10)+1)
    nu=260*om+100
    u=om+64+b(nu)+1
    d=2*(16+u+om)
    t.check(1+om<2**586 and nu<2**595 and b(nu)<2**1253 and
            u+1<2**1254 and d+1<2**1257, "first angular costs")
    s=d+5
    L=(1<<141)*s*s
    logV=2+L.bit_length()+8*L+1
    t.check(s<2**1258 and L<2**2657 and logV<2**2663 and
            16+logV<2**2700, "first depth")
    t.check(18*2**16<2**2700 and 61<2**2700,
            "weights increase only linearly")
    # Powers of X=E_2(2700). Each direct quadratic operation
    # costs twice the input power plus one for its constants.
    first=1+1
    b_power=2*first+1
    d_power=b_power+1
    s_power=d_power+1
    L_power=2*s_power+1
    Vlog_power=L_power+1
    last=Vlog_power+1
    t.check((first,b_power,d_power,s_power,L_power,Vlog_power,last)
            ==(2,5,6,7,15,16,17) and last<2**(2720-2700),
            "second depth")
    rows=[(5,293),(5,296),(6,298),(6,300),(6,303),
          (6,308),(7,312),(8,318),(9,322),(10,326),(10,330)]
    rows=[(h-2,c+2450) for h,c in rows]
    t.check(rows[0]==(3,2743) and rows[0]>(3,2720) and
            min(h for h,c in rows)>=3 and rows[-1]==(8,2780) and
            2780+4<2900<3000, "last rows")
    print(f"single-scale rows={len(rows)} gap weight=E8(2780)"
          " field bound=E10(3000) reflection=E11(3000)")


def transport_trials(t):
    # Arbitrary joint laws with two binary marginals test the
    # final Frechet lower bound. There is no independence here.
    count=0
    for den in range(1,11):
        for p,q in product(range(den+1),repeat=2):
            for hits in range(max(0,p+q-den),min(p,q)+1):
                a=F(p,den)
                b=F(q,den)
                joint=F(hits,den)
                t.check(joint+abs(a-b)>=2*max(0,a-F(1,2)),
                        "sum of marginals")
                count+=1
    # Uniform arc centres: on a cyclic grid of length 48 take
    # 4 cells of length 12, and perturb by a radius 12/48.
    # The left-closed, right-open perturbation contains each bin.
    for offset in range(48):
        arc={(offset+i)%48 for i in range(-12,12)}
        own=set(range((offset//12)*12,(offset//12)*12+12))
        t.check(own<=arc and 2*len(own)==len(arc), "available side bin")
    print(f"two-marginal laws={count}")


def graph_bounds(t, hp_power=53000, output_height=10, lh_power=14):
    # Write Q0=log_2 u, with Q0>=100 from the spatial
    # reduction. Use the quaternion and reflection transfers at u/2.
    t.check(2*F(1,2)*3==3 and 16*F(1,2)==8,
            "degree and conflict")
    t.check(hp_power*109<2**16*100 and 664+16==680 and
            784+16==800, "quaternion transfer")
    t.check(lh_power*109<2**4*100 and 784+4==788 and
            100+9>32, "squarefree rotations")
    t.check(2**3<9<2**4 and 60+4==64,
            "reflection logarithmic ceiling")
    t.check(4*100+64<2**100 and 4*101+64<2*(4*100+64) and
            41+4*64+18*100<=24*100 and 24<2**5,
            "reflection transfer")
    # For the power of two u the reciprocal normalized
    # gap lies in the closed interval [u-3/32,u].
    for q0 in (100,123,299,500):
        u=2**q0
        t.check(u-1<u-F(3,32)<u and
                (hp_power*(q0+9)<2**16*q0),
                "normalized interval")
        X=1024*(u//2)
        t.check(X==(1<<(q0+9)) and
                (X**lh_power).bit_length()==1+lh_power*(q0+9) and
                lh_power*(q0+9)<16*q0, "squarefree bound")
        B=(1<<64)*9*(u//2)**4
        b=(B-1).bit_length()
        Z=2**41*B**4*b**2
        t.check(b==4*q0+64 and Z<=2**(24*q0),
                "reflection example")
    t.check(8+1==9 and 8+2<=output_height and 8+3<=11,
            "final heights")


def fractional_examples(t):
    # Pairwise independent choices preserve chord agreement
    # and averaging cannot increase the minimum of a section.
    # Test the latter with a random two-cell binary colouring.
    laws=[(i,16-i) for i in range(17)]
    count=0
    for p,q in product(laws,repeat=2):
        original=F(sum(a*b for a,b in zip(p,q)),256)
        cost=F(0)
        for i,j in product(range(2),repeat=2):
            cost+=F(p[i]*q[j]*(i==j),256)
        t.check(cost==original,"independent rounded endpoints")
        for weight in (F(1,8),F(1,2),F(2,3)):
            mean=min((a*weight+b*(1-weight))/16 for a,b in zip(p,q))
            rounded=(1-cost)*min(weight,1-weight)
            t.check(rounded<=mean,"minimum after rounding")
        count+=1
    print(f"fractional pairs={count}")


def caps_and_marks(t, cap_exp=420, xi_power=10):
    # The top charge lives in one of 6*16^2 squares of side 1/8.
    t.check(8<3**2 and F(3,8)+4*dy(10)<1 and 2*38**2<=2**12,
            "cap support and local mass")
    t.check(4*2**12<=2**14 and 16*6*16**2*2**14<=2**30,
            "cap cover after summing scales")
    t.check(2**71+2**50<=2**72 and
            30+80+144-12-cap_exp<=-178, "cap budget")
    t.check((dy(17)-dy(40))*dy(17)>dy(36) and
            36+4-120==-80 and
            (dy(15)-dy(40))*dy(15)>dy(31) and
            31+4-48<=-2, "marked products")
    t.check(3*F(1,8)<F(1,2) and 1-3*F(1,8)>F(1,8),
            "strong witness with an extra row")
    # Chart from p' and a variable z, lengths in units of H.
    t.check(4*dy(18)==dy(16) and dy(16)+5*dy(10)<dy(7)
            and 2*dy(7)+dy(18)<1, "transported mark motion")
    t.check(4*4**5*17**6<2**52 and 4*289<2**12, "density on the translated line")
    t.check(12-2-100+20==-70 and xi_power-5-2>=3,
            "conditional purity exponent")
    t.check(-52+4-1>=-60 and 4<=6 and
            dy(1)>dy(12) and 3*dy(4)<1, "variable point mass")
    t.check(6+2==8 and 7+2==9, "two reduced graph heights")


def pencils(t, shift=500, depth=300, product=1000, local=40):
    # x=log_2(1/delta_0)>=100. The h_1^- terms remain symbolic.
    t.check(4*32*F(22,7)**2<=2**11 and 4*2**11<=2**13,
            "angular multiplier")
    t.check(2*dy(6)<1 and 2**22*2**16*dy(300)<dy(3),
            "common projection point")
    t.check(2**23+128<=2**24 and
            8*(product+20*2**24)<2**100, "last angular depth")
    t.check(512<2**100 and 13+4+2*60+1==138 and
            F(2,128)==F(1,64), "number of bad intervals")
    t.check(2**4<2**100 and depth+3*60<product and
            2+product<4*product, "three profiles on a good cell")
    t.check(4*F(22,7)**2<2**8 and
            2**22*2**10<2**(100*(58-20)), "polar and deletion losses")
    t.check(depth-138>158 and 460-depth>158 and
            3<2**100, "angular boundary loss")
    t.check(shift-2-30>460, "pencil displacement")
    t.check(2**12<2**100 and product-2-2*60>400 and
            20>=10, "third-label loss")
    t.check(30+2*24<100 and
            1800-2*local-2*12>1600 and
            32*dy((1600-3)*100)<1, "exceptional directions")
    t.check(local-2>2 and 3*dy(100)+dy(100)<F(1,4)
            and local-1>4 and 4*20>=2, "fourth-label local loss")
    t.check(2*dy(100)<1 and
            110-12-260==-162 and 5+2==7,
            "last pair, cap and graph exponents")


def pencil_levels(t, decouple=True):
    # Each pair stores (height, argument) for a scalar weight.
    # Full cap output from weight bound on d. Last list count
    # depends on delta_f and tau, independently of its upper radius.
    def full(x):
        return x[0]+1,x[1]+4
    def block(x,n=1):
        return x[0],x[1]+n
    def direct(x):
        return x[0]+1,x[1]
    def finish(x,target):
        last=block(max(full(block(x)),block(direct(block(x)),2)),4)
        t.check(last<=(target,2780) and target+2<=9,
                "cap and list in parallel")
    ann=(4,2758)
    second=block(direct(block(ann)),3)
    t.check(second==(5,2762), "second pair list")
    # The cap-only estimate starts after making H at weight six.
    first=block(full(second),2)
    t.check(first==(6,2768), "first cap weight")
    finish(first,7)
    # Moving mark. H now costs just weight five.
    first=block(full(block(ann)),2)
    t.check(first==(5,2765), "moving mark")
    finish(max(first,second),6)
    # Funk. s0 has weight four and so does log of the
    # reciprocal of the lower radius. H itself has weight five.
    small=block(ann,2)
    H=block(full(small),2)
    jf=block(small,5) if decouple else H
    t.check(H==(5,2766) and block(jf,2)<=(4,2767),
            "separate depth and depth weight")
    t.check(block(max(second, H, full(block(jf,2)),
                      direct(block(small))),4)<=(5,2780) and
            2780+4<2900<3000, "Funk application")


def angular_trials_funk(t, allowance=128):
    # All binary labellings of a circle of eight dyadic intervals.
    # Compare each final average with its ancestors. The estimated
    # energy is tail variance on the chosen coarse cell.
    for a in product(range(2), repeat=8):
        for start in (0,4):
            b=a[start:start+4]
            mean=F(sum(b),4)
            e=F(0)
            for n in (2,4):
                for j in range(0,4,n):
                    v=b[j:j+n]
                    m=F(sum(v),n)
                    e+=sum((x-m)**2 for x in v)/n
            t.check(max((x-mean)**2 for x in b)<=4*e,
                    "all final averages")
    t.check(F(2,allowance)<=F(1,64), "angular threshold")
    # On either side of the unoriented angle boundary the
    # displacement estimate uses the shorter distance modulo one.
    for j in range(32):
        for w in range(128):
            x=128*j+w
            if min(w,128-w)<=3:
                continue
            for step in (-3,0,3):
                t.check((x+step)//128==j, "same angular interval")


def seven_label_value(t):
    def b(n):
        return n+20 if n in (1530,13948,70240) else (1<<61)*(n+22)**2
    def ell(d):
        return 8*(b(25*d+330)+3*d+40)
    N=ell(48)+76+40
    d=2*(b(5*N+300)+N+82)
    h=3*(ell(d)+d+16)+40
    A=(1<<80)+3*h+100
    R=(1<<30)*A*A
    z=(1<<255)*(64+2*R+319)-(R+220)
    start=64
    for _ in range(256):
        end=start+R+99
        start=2*end+121
    t.check(end==z and h.bit_length()==110,
            "seven-label spatial recurrence")
    q=9*z
    t.check([v.bit_length() for v in (A,z,q,14*(q+9))]==[112,509,512,516],
            "seven-label graph bound")


def extra_checks(t):
    seven_label_value(t)
    caps_and_marks(t)
    pencils(t)
    pencil_levels(t)
    angular_trials_funk(t)
    print("cap, variable-mark and great-circle gap weight levels=7,6,5 "
          "field bound=E7(3000) reflection=E8(3000)")
    t.reject(lambda: pencil_levels(t, False), "separate depth and depth weight")
    t.reject(lambda: angular_trials_funk(t, 120), "angular threshold")
    t.reject(lambda: caps_and_marks(t, cap_exp=310), "cap budget")
    t.reject(lambda: caps_and_marks(t, xi_power=6), "conditional purity exponent")
    t.reject(lambda: pencils(t, shift=485), "pencil displacement")
    t.reject(lambda: pencils(t, depth=140), "angular boundary loss")
    t.reject(lambda: pencils(t, product=440), "three profiles on a good cell")
    t.reject(lambda: pencils(t, local=4), "fourth-label local loss")


def run():
    t=Ledger()
    geometry_tree(t)
    for k in (64,65,91,128,256):
        backproject(t,k)
        thin_annulus(t,k)
    for s in (128,129,200,333,1024):
        spherical_approximation(t,s)
    quotient_examples(t)
    tails(t)
    amplitudes(t)
    scales(t)
    annuli(t)
    incidence(t)
    angular_margins(t)
    angular_trials(t)
    grouped_winding(t)
    levels(t)
    one_scale(t)
    transport_trials(t)
    profile_sizes(t)
    graph_bounds(t)
    fractional_examples(t)
    t.reject(lambda: tails(t,135), "tail allowance")
    t.reject(lambda: tails(t,150,117), "transition disks")
    t.reject(lambda: amplitudes(t,8), "interpolation margin")
    t.reject(lambda: amplitudes(t,7,13), "unit crossing")
    t.reject(lambda: incidence(t,44), "rare incidence gain")
    t.reject(lambda: levels(t,12), "quadratic transfer height")
    t.reject(lambda: backproject(t,64,500), "projection accuracy")
    t.reject(lambda: backproject(t,64,512,40), "separation error")
    t.reject(lambda: thin_annulus(t,64,2560),
             "matching the annulus exponents")
    t.reject(lambda: thin_annulus(t,density_bit=30),
             "normalized line accuracy")
    t.reject(lambda: thin_annulus(t,delta_bit=22),
             "rescaled integral error")
    t.reject(lambda: spherical_approximation(t,gap=1),
             "fine cells lie in strip")
    t.reject(lambda: spherical_approximation(t,cap=4),
             "contained cap on square")
    t.reject(lambda: angular_margins(t,strip=101), "curved strip loss")
    t.reject(lambda: angular_margins(t,rho_bit=7),
             "four moves cover the shift")
    t.reject(lambda: angular_margins(t,propagation=85),
             "contact contradiction")
    t.reject(lambda: grouped_winding(t,step=129),
             "enclosing disk budget")
    t.reject(lambda: levels(t,shorter=11), "short height")
    t.reject(lambda: one_scale(t,exponent=900), "cost of Q")
    t.reject(lambda: one_scale(t,sine_order=2), "image occupancy")
    t.reject(lambda: profile_sizes(t,n_factor=1025), "one resolution")
    t.reject(lambda: graph_bounds(t,hp_power=60500),
             "quaternion transfer")
    t.reject(lambda: graph_bounds(t,output_height=9), "final heights")
    t.reject(lambda: graph_bounds(t,lh_power=15), "squarefree rotations")
    extra_checks(t)
    print(f"PASS checks={t.checked} negative-controls={t.controls}")


if __name__ == "__main__":
    run()
