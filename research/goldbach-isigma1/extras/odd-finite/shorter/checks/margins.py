"""Exact rational comparisons for the range 2^26 through 2^27."""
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


def upper(x):
    return narrow_log(x)[1]


pi,pi_hi,e,e_hi,c = parse("3.14159 3.14160 2.71828 2.71829 .595")

T,t = 2**25,R(5792)
H,U,b,m = parse("17.32 18.03 .003 .052")
z,w,v,o = parse("1.62 5.06 .00172 .00007")
ll,lh = narrow_log(2)
test(25*ll>H and 26*lh<U and 25*lh<R("17.33"),"scale")
test(t*t<T and 25*lh/t<b and (25*lh)**2/t<m, "decreasing ratios")
test(66*700**2<T and exp_lower(R(14))>700**2, "auxiliary scale")
test(15*c+R(35,700**2)+(R("3.5")*14+23)/700<10,"auxiliary masses")
test(R(".0025")**2*T/2>100 and R(".015")**2*T/66>100, "dilations")
test(2*sum(R(1,j*(j+2)) for j in range(1,65))>R("1.469"),"energy debit")
test(w*w<26 and z*t>9300 and upper(z)<R(".49") and upper(w)<R("1.625"),
     "length caps")
test(w*ceil_root(2*T)<60000, "moduli")
test(7*25*lh*(25*lh+1)/T<o,"direct masses")
test((R("1.7")*(1+1/H)+R("3.5")+23/H+35*z/H)/t<v
     and (2*upper(4)+35)*w/4<35*z,"primitive restoration")
test(9<narrow_log(9300)[0]<upper(9300)<10 and R("2.2")*135/9300<R(".032"),
     "unramified Euler increase")
test(R("2.17")-R(".032")-R("1.625")>R(".51"),"large-X subtraction")
test(32*c*b<R(".0572") and 16*c*b*R("2.41")<R(".069")
     and 16*c*b*R("1.5")<R(".043") and R("2.6")/(R(".65")**2-R(".25"))<R("15.1")
     and R("15.1")*c*b<R(".027"),"poles")
test(R(".0572")**4<(R(".010")-o)**4*t/5, "middle X pole")
print("scales and wave costs pass")

Q, K = 155,14
test(4*K*Q**2<T and Q**2+(2*pi_hi*K*R(35,16))**2<248**2,"major X")
test(2*b/t<R(".000002"),"periodic replacement")
test(2*(4+K)*Q*4096<T and 4*4096*1024<T and z*t>7660,"extra intervals")
test_sharp(156,R("1.5")*U,0,R(".29"))
test(U/(2*pi*K)<R(".205") and R("2.41")*U<44,"omitted radius")
test(Q>=105 and Q>=5*31 and R(1,36**2)<R(".705")/28**2,"singular truncation")
test(2**27<11*13*17*19*23*29*31,"six costs")
test(R(".68359375")-sum(R(".705")/(p-1)**2 for p in (11,13,17,19,23,29))
     >R(".664"),"remaining singular")
test(4*R(".664")/e_hi**2-R(Q+1,216*K*K)-R(64*(Q+1),T*T)>R(".3557"),"model")
test(1/exp_lower(R(".5"))<R(".607") and R("1.607")*lh<R("1.12"),
     "prime squares")
test(20**6<2**26 and (R(1,40)+R(1,8192))*26*lh<R(".46"),"higher powers")
test(3*R(".471")*R("1.58")*ceil_root(2)*b<R(".0095"),"proper powers")
print("model and power costs pass")


def f(x, pole=".069", g="2.17"):
    x=R(x)
    l=0 if x==1 else upper(x)
    return m*ceil_root(x)*(c/H*max(R(0),l-R(g))+v)+R(pole)/floor_root(x)+o


def d(s):
    s=R(s)
    return min(R(".36"),R(".10")+R(".26")*max(0,s-4)/7)


def ceil_units(x,k=10**6):
    return 1+(x*k).__floor__()


# At q=1 it suffices to consider the two extreme r in each comparison.
test(max(f(x,".027","1") for x in (1,R("25.2")))<R(".0275"),"q=1 extra interval")
test(max(f(x,".027","1") for x in (1,100))<R(".07"),"q=1 small r")
test(max(f(x) for x in (3,248))<R(".09992"), "all major pieces")
test(R("4.75")*R(".10")**3*2*K*(Q+1)/H**3<R(".0041"), "cubic cost")

# For X>=7 use f. When X<7 and q>=3, q is 3 or 5.
test(max(f(x,".043") for x in (3,7))<R(".027"),"special low X")
test(f(7)<R(".027") and R("3.6")*R(".027502")<R(".10"),"local minimum")
for s in (4,11):
    val=R("3.6")*(max(R(".0275"),f(R("1.87")*s*s))+R(".000002"))
    test(val<d(s) and val<R(".337"),("local major endpoint",s))
    print("local major endpoint",s,ceil_units(val))
test(R("3.6")*R(".1")==d(11),"major plateau")
test(R("7.4")**2<4*K and R(".205")<d(R("7.4")),"minor charge q<=155")
test(R(".29")<d(11) and 11**2<Q,"minor charge q>155")
test(max(f(x) for x in (3,156))+3*R(".205")<R("1.1"),"minor low X")
for x in (156,7660):
    val=f(x)+R(132,x)
    test(val<(R(".918") if x==156 else R("1.085")),("tangent condition",x))
    print("local tangent t+2a",x,ceil_units(val))

# Third radial integral by arctangent and the first two as in O.
x=(pi-2)/(pi+2)
y=(pi_hi-2)/(pi_hi+2)
test(R(1,4)+(x-x**3/3)/pi_hi>R(".319") and R(1,4)+(y-y**3/3+y**5/5)/pi<R(".32"),
     "first shell")
test(R(1,2)-1/(2*pi**2)>R(".449"),"first two shells")
test((1/(2*pi_hi)-1/(24*pi**3)-1/(8*pi))/pi_hi>R(".0374"), "third shell")
for j,r,int0,coef in [(1,*parse("1.87 .319 .314")),(2,*parse("6.4 .129 .125")),
                       (4,*parse("25.2 .0374 .034"))]:
    test(r**2>1+(2*pi_hi*j**2/4)**2 and r<=R("1.87")*j*j
         and R("1.87")*4096<7660,("radius",j))
    y=1-r*(R(".0275")/H+R(4096*20,j*j*T))
    test(y>0 and int0*y*y>coef,("retained radial mass",j))
    print("lower integral coefficient",j,(int0*y*y*10**6).__floor__())


def credit(D,j):
    def F(y,k):
        u=narrow_log(y/j)[k]
        return 2*y*u-R(".63")*y+R("8.5")*j*j/y
    a=R(5*j,2)
    b=max(R(4),a)
    h=2*narrow_log(R(64,j))[0]+R("1.37")-R("8.5")*j*j/64**2
    return (D-R(".36"))*h+R(".26")/7*(2*(b-4)+F(R(11),0)-F(b,1))


for row in ("17.32 17.55 15.61 1.255 .470 10 8.27 6.68",
            "17.55 18.03 14.67 1.220 .471 9.66 7.98 6.44"):
    h,U,A,D,C,g1,g2,g4=parse(row)
    test(h**4<A*exp_lower(h/2), ("A endpoint",h))
    test((R("1.0025")*(U+R(".347"))-R(".985")*R("1.469"))/(2*U)<C,
         ("energy bound",U))
    test(R(".29")+(c/2+v)*ceil_root(A/5)+R(".0572")+o<R(".90"), "small minors")
    for x in [R(".2"),z]:
        test_sharp(t*x,R("1.5")*U,(c*(R(".5")-R("1.68")/U)+v)*ceil_root(x*A)+R(".01"),D)
    test((c*(R(".5")-R(".51")/U)+v)*ceil_root(w*A)/2+o<D,("large minors",U))
    vals=[credit(D,j) for j in (1,2,4)]
    test(all(a>b for a,b in zip(vals,(g1,g2,g4))),("saved weights",U,vals))
    print("three lower credits",U,*[(10**6*q).__floor__() for q in vals])
    score=R(".3557")-R(".0041")-R(".0095")-D*C+(R(".314")*g1+R(".125")*g2+R(".034")*g4)/U
    test(score>R(".0029"),("score",U,score))
    print("score",U,score)
test(100*e*e*R(".0029")>4*R(".7")**3,"ordered count")
print("all margins pass")
