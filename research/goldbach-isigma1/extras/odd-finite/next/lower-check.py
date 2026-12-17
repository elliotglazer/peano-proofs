"""Independent rational checks of the even-companion proof and combined rows."""
from fractions import Fraction as R
from math import isqrt, prod
from functools import lru_cache


def test(condition, label):
    if not condition:
        raise ArithmeticError(label)


def parse(row):
    return tuple(R(x) for x in row.split())


def exp_lower(x):
    # Truncation through 48. All arguments are positive.
    out = R(1)
    for j in range(48, 0, -1):
        out = 1 + out*x/j
    return out


def exp_upper(x):
    test(0 < x < 15, "exponential tail range")
    return exp_lower(x) + x**49/prod(range(1, 50))/(1-x/50)


@lru_cache(None)
def narrow_log(x):
    # Determine an interval of length 10^-7 using a positive exponential.
    x = R(x)
    scale = 10**7
    l, h = 0, 12*scale
    while h-l > 1:
        m = (l+h)//2
        if exp_lower(R(m,scale)) < x:
            l = m
        else:
            h = m
    a, b = R(l,scale), R(h,scale)
    test(exp_upper(a) < x < exp_lower(b), ("log bracket", x))
    return a,b


def ceil_root(x):
    x = R(x)
    out = R(1+isqrt((10**18*x.numerator)//x.denominator),10**9)
    test(out**2 > x, "upper root")
    return out


def test_sharp(v, p, k, target):
    # p / v^.9 + k < target, using an exact tenth power.
    test(target > k and (target-k)**10*v**9 > p**10,
         ("endpoint",target,p,k))


def floor_root(x):
    out = ceil_root(x)-R(1,10**9)
    test(out**2 <= x, "lower root")
    return out


def qlog(x):
    return narrow_log(x)[1]


# At the lower scale. For every use of a bound L^j/sqrt(T)
# monotonicity follows by differentiating at L>18.7.
T = 2**27
h,c,m,z,w,rho,cost,o = parse("18.7 .595 .0303 1.62 5.06 3.142 .0054 .000004")
pi,piu,e1,e2 = parse("3.14159 3.1416 2.71828 2.71829")
b = R(".00162")
l2,u2 = narrow_log(2)
l3,u3 = narrow_log(3)
H = R(11585)
L0 = 27*u2
test(27*l2>h and 28*u2<R("19.41") and H**2<T, "lower scale")
test(L0**4<R("10.6")*H and L0**2<m*H and L0<b*H, "ratios")
test(66*1400**2<T and 15*c+R(35,1400**2)+(R("3.5")*15+23)/1400<10
     and R(19,7)<e1 and 1400**2*7**15<19**15, "lower mass scales")
test(10<R(".008")*1400 and 10**2 < R(".0013")**2*T/2,"mass bounds")
test(3*(h/2+R("1.63"))*(h+1)+R("3.5")*h+23 < R("2.2")*h*h,
     "nonunits")
test(2*R("1.63")+35<3*h and qlog(w)<R("1.63")
     and 4*w/H+R("2.2")*b<cost, "vertical and zero")
test(32*c*b<R(".032") and b*(L0+1)/H<o,"pole and parity")
test(R(".65")*l3>R(".7") and R(".23")**2<4*R(".2695")*R(".1"),
     "Euler ratio")
test(9<narrow_log(18500)[0]<qlog(18500)<10 and R("2.2")*135/18500<R(".02"),
     "remaining Euler increase")
test(qlog(z)<R(".49") and z*H>18500,"split")
test(w*w<26 and 4*(rho**2/z**2+z**2)<w*w and (14*rho)**2<3*w**4,
     "even companion endpoint bounds")

# Adverse example for rounding to the unpreferred sign.
n = 2*T+1
k,a,k2,a2 = 20399,8160,10197,4079
B = rho*n/2
s = k*k
test(k*a2-k2*a == 1 and 0<2*k2<k and z*z*n/2<s<B,"reduced basis")
test(48*k*R(35,16)<T,"sample outside major arcs")
qminus, qplus = 2*(k-k2), 2*(k+k2)
test(qminus*qminus+4*(B/k)**2<w*w*n/2 and qplus*qplus>13*n,
     "opposite choices of even companion")
print("scale, Euler and companion tests pass")
print("positive orientation of the two even choices gives denominators",qminus,qplus)

test(4*24*215**2<T and 4*76**4<T and 2*25*215*76**2<T,
     "separation")
test(215**2+(48*piu*R(35,16))**2 < 400**2 and 2*76**2<w*H, "major, local X")
test(qlog(R("6.4"))<2 and qlog(100)<R("4.61"),"q=1")
for X,a,u in map(parse,("6.4 2 .019","100 4.61 .053")):
    test(16*c*b + (c*(a-1)/h+cost)*m*ceil_root(X)+o < u,"q=1 error")
test(16*c*b*R("2.41")<R(".0375"),"local pole")


def fmax(x):
    # x denotes the squared argument of f.
    return (m*ceil_root(x)*(cost + c/h * max(0,qlog(x)-R("2.12")))
            + R(".0375")/floor_root(x) + o)


e = R(".000001")
test(fmax(3)<R(".022") and fmax(400)<R(".0799") and 2*b/H<e,"full major")
test(R("2.5")*R(".08")**3*10368/h**3<R(".0021"),"major cubic")
test(2*R(".6932")<R("1.4") and 24*R("2.41")<58
     and 4*58<R("1.86")*125,"principal coefficients")
test(24<R(".16")*48*pi and R("19.41")<R(".129")*48*pi,"principal within Q")
test(R("19.41")*R("2.41")<47,
     "principal constants")
test(4*R("19.41")*R("2.41")<R("1.86")*101,"outer principal")
loss = R(".019")/h+R(5800*25,T)
test(R(".319")*(1-2*loss)**2>R(".316") and
     R(".129")*(1-R("6.4")*loss)**2>R(".125"),"energy")


def d(s):
    return min(R(".08")+R(".02")*s,R(".36")) if s<=34 else R(".36")*s/34


test(R("4.5")*(R(".022")+e) < d(1) and R("4.5")*(fmax(6)+e)<d(1)
     and R("4.5")*(fmax(392)+e)<d(14),"major linear piece")
test(R(".08")+R(".16")<d(R("9.7")) and R("9.7")**2<96
     and R("29.4")**2>4*215, "minor range")
test(fmax(2*R("29.4")**2)+R(".129")<d(14),"short rows, q<=215")
test(fmax(2*R("14.7")**2)+R(".16")<d(14)
     and fmax(R("1.6")*R("29.4")**2)+R(".16")<d(14),
     "common rows, q<=215")
for j,p,k in [(1,47,R(2)),(2,101,R(2)),(1,58,R(2)),(2,125,R("1.6"))]:
    caps = {47:".303 .311 .776", 101:".339 .357 .786",
            58:".355 .320 .778", 125:".336 .341 .688"}[p]
    for i,s in enumerate((j*R("14.65"),R(34),R(76))):
        cap = parse(caps)[i]
        bound = max(R(".022"),fmax(k*s*s))+R(p,s*s)
        test(bound<cap<=d(s),("charge",s,j,p))
test(2*R("1.003")*R(".381")<R(".77") and
     R(".381")+4*piu*R("1.003")*ceil_root(ceil_root(R(".381")/24**2))<3,
     "large arcs")
test(3*m<z and exp_lower(R(12))>160000 and
     (c/2+cost)*ceil_root(3)*24**3/160000+R(".0321")<R(".08"),
     "large arcs, major bound")
print("major, local and final-row estimates pass")

test_sharp(R(216),R(36),R(0),R(".29"))
test(R(".032")**4<(R(".0048")-o)**4*H/5,"middle pole")
test(R(1,2)+l2+l3/6>R("1.37"),"harmonic intercept")
test(R("14.65")**2<215<R("14.7")**2,"window split")
test(L0+u2<R("19.41") and R("19.41")+u2<30*l2
     and u2-l3/29<R(".656") and u2-l3/30<R(".657") and u2<R(".6932"),
     "bit lengths")
primes = (11,13,17,19,23,29,31,37,41,43)
test(prod(primes[:7])>2*e2**19/R(".59")>2**29
     and prod(primes[:9])>2*exp_upper(R(12))**2,"negative factor counts")
first = R(3,4)*R(15,16)*R(35,36)
remaining=lambda j:first-R(".705")*sum(R(1,(p-1)**2) for p in primes[:j])
test(remaining(6)>R(".664") and remaining(7)<R(".664")
     and remaining(8)>R(".663") and R(1,46**2)<R(".705")/36**2
     and remaining(10)-R(1,88)>R(".65"),"truncations")
test(R(216,216*24**2)+R(64*216,T*T)<R(".0018")
     and R(".381")/216+64*R(".381")*(R(24)/T)**2<R(".0018"),"model tails")
test(25**6<2**28 and 16000**2<2**28 and
     28*u2*(R(1,50)+R(1,16000))<R(".4"),"powers beyond squares")
test(3*R(".478")*R("1.8")*ceil_root(2)*b<R(".006") and
     3*R(".501")*R("1.8")*ceil_root(2)*24/160000<R(".006"),"powers")
print("singular and power comparisons pass, seven factors exceed first-row allowance")


def credit(D,j):
    # The coefficient of log(76/j) is 2D after combining terms.
    k = R("8.5")*j*j
    Q = lambda y,side:2*y*narrow_log(R(y,j))[side]-R(".63")*y+k/y
    return (2*D*narrow_log(R(76,j))[0]+(D-d(76))*(R("1.37")-k/76**2)
            + R(".02")*(2*j+Q(14,0)-Q(2*j,1))
            + R(".36")/34*(-R(".63")*76+k/76-Q(34,1)))


def row(data):
    a,U,A,D,C,G1,G2,J,pi0,small,m1,m2,even,score,countlog = parse(data)
    if a:
        test(a**4<A*exp_lower(a/2),"A at lower bound")
    test(max(small,m1,m2,even)<=D,"printed maxima")
    test(R(".29")+(c/2+cost)*ceil_root(A/5)+R(".0321")<small,"small X")
    if U:
        p,base,inv = R("1.5")*U,H,1/U
    else:
        p,base,inv = R(36),R(160000),R(0)
    coeff = c*(R(".5")-R("1.63")*inv)+cost
    test_sharp(base/5,p,coeff*ceil_root(A/5)+R(".0048"),m1)
    test_sharp(base*z,p,coeff*ceil_root(A*z)+R(".0048"),m2)
    test((c/2*(R(".5")-R(".47")*inv)+R(".0028"))*ceil_root(w*A)+o<even,
         "four-divisible X")
    test((R("1.0013")*(1+R(".347")*inv)-R(".992")*R("1.469")*inv)/2<C,
         "energy")
    if U:
        test(D>d(76) and credit(D,1)>G1 and credit(D,2)>G2,"credits")
    test(4*pi0>e2**2*(J+R(".0018")),"model integral")
    value = J-R(".0081")-D*C+(R(".316")*G1+R(".125")*G2)*inv
    test(value>score and 6*e1**2*score>4*countlog**3,"score and count")
    print("D =",D,"lower comparison",value)


rows = [
    "0 18.9 10.60 1.057 .472 7.91 6.51 .3576 .664 .764 .398 1.052 1.056 .0258 .657",
    "18.9 19.41 10.05 1.032 .473 7.66 6.30 .3576 .664 .752 .391 1.030 1.030 .0266 .657",
    "19.4 20.5 8.69 .970 .474 7.04 5.76 .357 .663 .722 .371 .969 .960 .0327 .6932",
    "20.5 24 6.25 .850 .478 5.84 4.73 .357 .663 .661 .332 .846 .820 .0441 .6932",
    "24 0 2.05 .60 .501 0 0 .350 .65 .517 .202 .558 .489 .0412 .6932",
]
for line in rows:
    row(line)
test(6*e1**2*R(".031")>4*R(".6932")**3,"larger-range count")
print("both short rows and all five combined rows pass")
