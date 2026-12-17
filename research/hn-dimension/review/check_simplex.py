"""Exact checks for the dimensions 3 and 4 simplices and the small-dimensional sphere bounds.
No external packages. Run in Python 3 with or without -O.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd


def require(value, detail):
    if not value:
        raise ValueError(detail)


def series(d, degree=49):
    # [X^j] in Omega_d(sqrt(X)) with radian argument
    c = [F(1)]
    for j in range(1, degree + 1):
        c.append(-c[-1] / (2*j*(d + 2*j - 2)))
    return c


def lower(d, bound, degree=49, single=False):
    c = series(d, degree)
    if d == 3:
        for j in range(len(c)):
            c[j] *= 1 + F(2,5)*F(3,8)**j + F(7,40)*(F(27,128)**j + 3*F(251,128)**j)
    if d == 4 and not single:
        for j in range(len(c)):
            c[j] *= 1 + F(2, 5)**j / 8 - F(29, 40)*F(31, 32)**(2*j)
    c[0] += bound
    return c


def clear(c):
    scale = 1
    for t in c:
        scale = scale // gcd(scale, t.denominator) * t.denominator
    v = [int(t * scale) for t in c]
    require(all(v[i] == c[i] * scale for i in range(len(v))), "denominator")
    return v, scale


def transform(c, a, b):
    # Horner expansion of (1+Z)^n P((a+bZ)/(1+Z)).
    v = [c[-1]]
    for j, t in enumerate(reversed(c[:-1]), 1):
        v = [a*x+b*y+t*comb(j, k) for k, (x, y) in
             enumerate(zip(v + [0], [0] + v))]
    return v


def sign_check(d, end, bound, subdivisions=1, single=False):
    n = 63 if d == 3 else 49
    poly = lower(d, bound, n, single)
    # For t <= 34 the basic series term ratio for j -> j+1,
    # j >= 49, is below 1/8. The coefficient multiplier is between
    # 11/40 and 9/8 for d=4. For d=3 it is a positive mixture with
    # ratio at most 251/128, which is below (9/8)/(11/40).
    require(F(end**2, 2*(n+1)*(d+2*n)) * F(9,8) / F(11,40) < 1, "tail")
    p, scale = clear([x / subdivisions**(2*j) for j, x in enumerate(poly)])
    low = F(1)
    for i in range(end * subdivisions):
        w = transform(p, i*i, (i+1)**2)
        for k, v in enumerate(w):
            require(v > 0, ("negative coefficient", d, i, k))
            low = min(low, F(v, scale*comb(n, k)))
    return low


def horner(c, x):
    v = 0
    for t in reversed(c):
        v = x*v + t
    return v


def energy(d, point, bound):
    # Squared radius derivative E = F^2 + (x/d)^2 G^2 with G in d+2.
    values = []
    for m in [d, d+2]:
        c = series(m)
        values.append(max(abs(horner(c[:j+1], point**2)) for j in [48,49]))
    e = values[0]**2 + (F(point,d)*values[1])**2
    require(e < bound**2, ("energy", d, point))
    return e


def second_check(d, end, bound, single=False):
    # Independent proof via chords of width 1/32. Use partial sums of
    # individual series, with opposite truncation parity for the negative term.
    # Every error from linear interpolation is <= h^2/8 by |F''| <= 1.
    # Dimension 3 has sum of weights times squared radii below 3.
    n = 32
    m = 68 if d == 3 else 54
    c = []
    for j in range(m+1):
        denominator = factorial(j)
        for k in range(j):
            denominator *= (2*d+4*k) * n*n
        v = F((-1)**j, denominator)
        if d == 3:
            c.append(v*(1+F(2,5)*F(3,8)**j + F(7,40)*(F(27,128)**j + 3*F(251,128)**j)) if j < m else F(0))
        elif d == 4 and not single:
            c.append(v*((1+F(2,5)**j/8 if j < m else 0)-F(29,40)*F(961,1024)**j))
        else:
            c.append(v if j < m else F(0))
    require(F(end**2,2*m*(d+2*m-2))*2 < 1, 'chord series tail')
    c[0] += bound
    v, scale = clear(c)
    y, j = min((horner(v, j*j), j) for j in range(end*n+1))
    margin = F(y, scale) - F(1,(8 if d == 3 else 16)*n*n)
    require(margin > 0, ("interpolation", d, j))
    return margin, j


def run():
    # floor values displayed in millionths
    rows = [(3,30,F(89,1000)),(4,34,F(1,50)),(5,6,F(4,45)),(6,6,F(3,40)),(7,7,F(1,24)),(8,8,F(1,24))]
    for d, end, b in rows:
        x = sign_check(d,end,b)
        y, j = second_check(d,end,b)
        print("dimension",d,"polynomial and chord margins (millionths)",int(x*10**6),int(y*10**6),"chord node",j)
    x = sign_check(4,5,F(9,64),single=True)
    y, j = second_check(4,5,F(9,64),single=True)
    print("dimension 4 standalone margins (millionths)",int(x*10**6),int(y*10**6),"chord node",j)
    for d, end, b in [(4,5,F(9,64)),(4,20,F(1,50)),(4,32,F(1,100))]+rows[2:]:
        val = energy(d,end,b)
        print("dimension",d,"energy at",end,"<",(int(val*10**9)+1),"/ 10^9")
    r = F(19,14)
    require(sum(F(1,factorial(j)) for j in range(6)) > 2*r, "e/2 > 19/14")
    require(F(4,45)*6*r**2 < F(63,64),
            "uniform exponent slack")
    require((1-7*F(9,64))/8 == F(1,512), "dimension 4 direct gap")
    require(96*2**14*512*25<2**36, "dimension 4 direct size")
    require(96*2**14*1024*26<2**36, "dimension 4 simplex size")
    for d,x,q,b in [(4,F(5),F(2,15),F(9,64)),(5,F(11,2),F(1,12),F(4,45))]:
        p = series(d,7)
        deriv = [-j*p[j] for j in range(1,len(p))]
        require(all(y>0 for y in transform(deriv,0,x*x)), "derivative of partial sum")
        vals = [horner(series(d,n),x*x) for n in (7,8)]
        dv = [horner(series(d+2,n),x*x)*x/d for n in (7,8)]
        require(-q < vals[0] < vals[1] < 0, "7th lower sum")
        require(0 < dv[0] < dv[1] < F(3,100), "derivative")
        require(q*q+F(3,100)**2<b*b, "one point energy")
        print("dimension",d,"endpoint",x,"value >",-q,"derivative magnitude < 3/100")
    require(34**2 * F(2,5) > 20**2 and 34*F(31,32)>32,"radii")
    require(F(1,100)*(1+F(29,40))+F(1,50)/8 < F(1,50), "tail comparison")
    # F3(x) = sin(x)/x, R>3/5, S>9/20 and T>4/3.
    require(F(3,8)>F(3,5)**2 and F(27,128)>F(9,20)**2 and F(251,128)>F(4,3)**2, "radii 3")
    require((1+F(2,3)+F(7,40)*(F(20,9)+F(9,4)))/30 < F(89,1000), "3D tail")
    d3 = F(89,1000)
    g3 = (d3+1+F(2,5)+F(7,10))/6-d3-F(11,40)
    require(g3 == F(1,1200) and g3/F(53,20) == F(1,3180)>F(1,4096), "3D gap")
    print("tetrahedron gap",g3,"normalization",g3/F(53,20))
    a = F(5,4)
    gap = (F(1,50)+1+F(1,8)-F(29,40))/9-F(1,50)-F(1,40)
    require(gap == F(1,600) and gap/a==F(1,750)>F(1,1024), "gap")
    # Generate all match patterns on up to six points independently
    # and check both directed-pair convention and threshold signs.
    def patterns(a, n):
        if len(a)==n:
            yield a
            return
        for j in range(max(a)+2):
            yield from patterns(a+[j],n)
    for n in (4,5):
        weights = (F(2,5),F(7,10)) if n==4 else (F(1,8),)
        for w in weights:
            seen = 0
            for c in patterns([0],n+1):
                seen += 1
                val = sum((1 if i*j else -1) for i in range(n+1)
                          for j in range(n+1) if i!=j and c[i]==c[j])
                require(w*val/(2*n) >= -w/n, "ordered pairs test")
            require(seen == (52 if n==4 else 203), "partitions")
    require(all(comb(i, 2)-i >= -1 for i in range(6)), "local test")
    for d, end, b in [(3,30,F(88,1000)), (4,34,F(19,1000)), (5,6,F(8,100)), (7,7,F(1,25))]:
        try:
            second_check(d,end,b)
        except ValueError:
            continue
        raise ValueError(("failed negative control",d))
    print("simplex gap",gap,"normalization",gap/a,"four controls rejected")


if __name__ == "__main__":
    run()
