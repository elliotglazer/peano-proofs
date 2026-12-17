"""Independent verification of the exact inequalities in the proposed Corollary 18.
The uniform arguments are in review.md. This script checks their finite inputs.
"""
from fractions import Fraction as F
from math import factorial, comb, isqrt


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def term(n, j, square):
    q = factorial(j) * 2**j
    for i in range(j):
        q *= n+2*i
    return F((-square)**j, q)


def endpoint(n, b, upper, goal):
    coef = [term(n,j,b*b) for j in range(8)]
    next_coef = [term(n+2,j,b*b) for j in range(8)]
    require(-upper < sum(coef) < sum(coef[:7]) < 0, "endpoint values")
    require(0 < sum(next_coef) < sum(next_coef[:7]) < F(3*n,100)/b, "derivative bounds")
    shifted = [(-1)**i * sum(comb(j,i)*coef[j] for j in range(i,8)) for i in range(1,8)]
    require(min(shifted)>F(1,1000), "shifted coefficients")
    require(upper**2 + F(3,100)**2 < goal**2, "energy comparison")
    require(b**2 < 14*(n+12), "alternating remainder")
    print("base",n,"least shifted coefficient",min(shifted))


def nodes():
    # Independently expand sin(x)/x. Clear (127!) * (2^17)^63.
    N, q = 63, 2**17
    den = factorial(127)*q**N
    coeff = []
    for j in range(N+1):
        v = 40*128**j + 16*48**j + 7*27**j + 21*251**j
        weight = 25*v
        coeff.append((-1)**j * weight * (den // (factorial(2*j+1)*q**j)))
    coeff[0] += 89*den
    vals = []
    for i in range(961):
        a = 0
        for c in reversed(coeff):
            a = a*i*i+c
        vals.append((a, i))
    m, i = min(vals)
    require(i==549 and (m*10**6)//(1000*den)==193, "node minimum")
    require(251*960**2<q*128*129, "alternation")
    require(F(128*40+48*16+27*7+251*21,128*40*3)<1,"second derivative")
    require(F(1,8*32**2)<F(193,10**6), "chords")
    require(m*10**6<194*1000*den, "reject raised bound")
    print("nodes",len(vals),"minimizer",i,"floor millionths",(m*10**6)//(1000*den))


def sizes():
    # k is the greatest integer with k² < 36 r^(d-2).
    m = 3*259025+1184
    J = 2**72*m
    require(J+1400*m+4 < 4*10**27 < 2**92 < 2*J, "planar bound")
    require(2**32>=max(1024*3180,2) and 14*32==448<2**92, "three-space bound")
    require(96*2**14*512*25 < 2**35, "dimension four")
    r = F(19,14)
    require(sum(F(1,factorial(j)) for j in range(6))>2*r, "dimension recurrence")
    require(F(4,45)*6*r*r < F(63,64), "base comparison")
    require(r*9<16 and r<2, "ceiling induction")
    sample = []
    for d in range(2,513):
        k = isqrt((36*19**(d-2)-1)//14**(d-2))
        require(k*k*14**(d-2)<36*19**(d-2)<=(k+1)**2*14**(d-2), "ceiling")
        if d<=12:
            sample.append(k+1)
        if d<4:
            continue
        e=(d+1)//2+7
        require(64*k<=2**e,"gap")
        if d==4:
            continue
        extra=32*(d-1).bit_length()
        require(extra<2**(26+e), "log term")
        U=d*(2**(26+e)+extra)
        require(U < d*2**(27+e) < 2**max(128,d), "order")
    require(34+64+7<128, "bounded range")
    require(8*34+4<3*128, "unbounded range")
    print("d=2,...,12 target chromatic numbers",sample)
    print("planar sharp exponent",J+1400*m+4)
    print("size diagnostics d=2,...,512 complete")


if __name__ == "__main__":
    endpoint(4,F(5),F(2,15),F(9,64))
    endpoint(5,F(11,2),F(1,12),F(4,45))
    nodes()
    sizes()
