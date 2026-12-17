"""Independent endpoint audit of the first two odd-frequency drafts."""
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


def major(x,a,g):
    upper = (c*(a-g)/h + cost)*m*ceil_root(x)
    y = R(".078") - R(".000003") - upper
    test(y>0 and y**4*x > R(".023")**4, ("major",x,a))


h,c,cost,m = parse("19.4 .595 .0036 .0231")
S=2**14
D0=c/2+cost
l2,u2=narrow_log(2)
l3,u3=narrow_log(3)
test(l2>R(".693") and u2<R(".6932") and l3>R("1.09"),"small logs")
test((28*u2)**4<S*R("8.67") and (28*u2)**2<S*m
     and 28*u2<S*R(".001186"),"T constants")
test((R("1.5")*2*(h/2+R("1.35"))*(h+1)+R("3.5")*h+23)<R("2.2")*h*h,
     "deleted mass")
test(6*(1+R("1.5")*10)*(9*10+45)<20000
     and narrow_log(20000)[0]>9 and narrow_log(20000)[1]<10,
     "exceptional progression")
test(R("3.142")**2*4 < 3*R("1.91")**4, "shortest vector")
test_sharp(R(216),R(36),R(0),R(".29"))
test(R(".023")**4 < (R(".0032")-R(".000002"))**4*3276,
     "changed pole")
for x,a,g in map(parse,("545 6.31 2.12","100 4.61 1")):
    test(narrow_log(x)[1] < a,"major log")
    major(R(1),a,g)
    major(x,a,g)
test(R(".381")+4*R("3.1416")*R("1.003")/6 < 3, "large q")
test(R(".381")*6**4<24**2, "large q root")
print("mass, Euler, principal and major endpoint tests pass")

# Displayed local charge margins use convexity only on linear pieces.
def local(s, extra):
    g=narrow_log(2*s*s)[1]
    return (R(".0176")+m*ceil_root(2)*s*(c*(g-R("2.12"))/h+cost)
            + extra/s**2)


test(local(R("29.4"),0)+R(".16")<R(".36"),"inside Q")
for s,a,b in map(parse,("14.65 58 .348","29.30 125 .324","40 58 .298",
                        "40 125 .339","90 58 .719","90 125 .727")):
    test(local(s,a)<b,("local charge",s,a))
test(R(".5")+l2+l3/6>R("1.37"),"harmonic intercept")
print("all printed local comparisons pass")


def credit(D,j):
    # Collect the log(90/j) coefficient, including the terminal mass.
    s=R("14.5")
    k=R("8.5")*j*j
    f=lambda y,t: 2*y*narrow_log(y/j)[t]-R(".63")*y+k/y
    return (2*D*narrow_log(R(90,j))[0] + (D-R(".81"))*(R("1.37")-k/90**2)
            + R(".28")/s*(f(s,0)-f(R(2*j),1))
            + R(".009")*(-R(".63")*90+k/90-f(R(40),1)))


primes=(11,13,17,19,23,29,31,37,41)
test(prod(primes)>2*exp_upper(R(12))**2,"negative factor limit")
S0=R(3,4)*R(15,16)*R(35,36)
remaining=lambda n:S0-R(".705")*sum(R(1,(p-1)**2) for p in primes[:n])
test(R(1,46**2)<R(".705")/36**2 and remaining(8)>R(".663")
     and remaining(9)<R(".663"),"eight and nine factors")
test(4*R(".663")>R(".3588")*R("2.71829")**2,"first four model")
test(4*R(".65")>R(".3518")*R("2.71829")**2,"last model")
print("odd singular stress passes, nine-prime lower estimate insufficient")


def row(r, first):
    U,A,D,C,left,right,score,d1,d2,d3,d4=parse(r)
    # Check the four displayed bounds, including the rounding.
    if U==0:
        p, base, factor = R(36), R(160000), D0
    else:
        p, base = R("1.5")*U, R(S)
        factor = D0-c*R("1.47")/U
    test(max(d1,d2,d3,d4)<=D,"printed maxima")
    test(R(".29")+D0*ceil_root(A/5)+R(".0231")<d1, "small X")
    test_sharp(base/5,p,factor*ceil_root(A/5)+R(".0032"),d2)
    test_sharp(base*R("1.91"),p,
               factor*ceil_root(A*R("1.91"))+R(".0032"),d3)
    test((c/2*(R(".5")+R("1.35")/h)+cost)*ceil_root(R("3.82")*A)
         +R(".000002") < d4, "large X with even k")
    shadow=R("1.001")/2
    if U:
        shadow+=(R("1.001")*R(".347")-R(".995")*R("1.469"))/(2*U)
        test(credit(D,1)>left and credit(D,2)>right,"cumulative weights")
    test(shadow<C,"mean square")
    J=R(".350") if first or U==0 else R(".357")
    lower=J-R(".007")-D*C
    if U:
        lower+=(R(".317")*left+R(".125")*right)/U
    test(lower>score,"rounded lower score")
    q=24 if first else 6
    s=R(".6932") if first or U==0 or U>20 else R(".657")
    test(q*R("2.71828")**2*score>4*s**3,"integer conclusion")
    print("D =",D,"normalized lower fraction",lower)


for a,y in map(parse,("19.6 8.19","20 7.27","20.4 6.45","21 5.36","24 2.05")):
    test(a**4<y*exp_lower(a/2),("A bound",a))
test(20<29*l2 and u2-l3/30<R(".657"),"first two bit lengths")
for line in ("20.4 8.67 1.06 .474 8.16 6.72 .0085 .710 .365 1.057 .996",
             "24 6.45 .94 .478 6.91 5.64 .0143 .656 .329 .936 .859",
             "0 2.05 .65 .501 0 0 .0173 .506 .200 .600 .485"):
    row(line,True)
for line in ("19.6 8.67 1.05 .473 8.05 6.63 .0258 .710 .362 1.050 .996",
             "20 8.19 1.025 .473 7.79 6.40 .0286 .699 .354 1.024 .968",
             "21 7.27 .975 .474 7.28 5.95 .0331 .677 .338 .973 .912",
             "24 5.36 .855 .478 6.03 4.88 .0463 .625 .302 .854 .784",
             "0 2.05 .61 .501 0 0 .0373 .506 .200 .600 .485"):
    row(line,False)
print("both sets of endpoints and lower counts pass")

