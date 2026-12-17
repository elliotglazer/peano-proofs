"""Exact rational comparisons for the range 2^27 through 2^28."""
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
T = 2**26
t = R(8192)
H,U,b,m = parse("18.02 18.72 .00221 .0397")
l2,u2 = narrow_log(2)
test(26*l2>H and 27*u2<U, "scale")
test(H**4<exp_lower(H/2)*R("12.89"), "A at the first row")
test(R("18.2")**4<exp_lower(R("9.1"))*R("12.26"), "A at second row")
test(26*u2/t<b and (26*u2)**2/t<m, "decreasing ratios")
test(66*1000**2<T and exp_lower(R(14))>1000**2, "auxiliary argument")
test(15*c+R(35,1000**2)+(R("3.5")*14+23)/1000<10,"dilated masses")
test(R(".0018")**2*T/2>100,"upper dilations")

# The sharpened arithmetic comparison and the two primitive lists.
z,w,v,o= parse("1.62 5.06 .0012 .00004")
test(w*w<26 and z*t>13200 and upper(z)<R(".49") and upper(w)<R("1.625"),
     "length caps")
test(w*ceil_root(2*T)<60000 and 2*3*5*7*11*13*17>60000,"distinct primes")
test(sum(R(1,p-1) for p in (3,5,7,11,13))+R(1,2)<R("1.7"),"descent sum")
test(7*26*u2*(26*u2+1)/T<o,"direct masses")
test((R("1.7")*19/18+R("3.5")+R(23,18)+35*z/18)/t<v
     and (2*upper(4)+35)*w/4<35*z,"vertical and restored masses")
u=R("1.15")
test(upper((u+1)/R(".65"))-narrow_log(2*pi/R(".65"))[0]-1/(2*(u+1))-1/u
     <-R("2.17"),"improved digamma at r=1")
test(narrow_log(2*pi/R(".665"))[0]>R("2.17"),"q=1,4 large r")
test(9<narrow_log(13200)[0]<upper(13200)<10 and R("2.2")*135/13200<R(".025"),
     "unramified Euler")
test(32*c*b<R(".0421") and 16*c*b*R("2.41")<R(".051"), "poles")
test(R(".0421")**4<(R(".007")-o)**4*t/5, "middle X pole")
test_sharp(192,R("1.5")*U,0,R(".29"))
print("scale, descent, gamma, poles and Euler comparisons pass")

# Major radius and q=1 at both lengths.
Q,K=191,19
test(4*K*Q**2<T and Q**2+(2*pi_hi*K*R(35,16))**2<324**2,"major X")
test(2*b/t<R(".000001"),"periodic replacement")
test(upper(R("6.4"))<2 and upper(100)<R("4.61"),"small q logs")
for X,a,y in map(parse,("6.4 2 .025","100 4.61 .07")):
    test(16*c*b+(c*(a-1)/18+v)*m*ceil_root(X)+o<y,"small q wave")


def f(x):
    x = R(x)
    return (m*ceil_root(x)*(c/18 * max(R(0),upper(x)-R("2.17"))+v)
            + R(".051")/floor_root(x) + o)


def d(s):
    s=R(s)
    return min(R(".08")+R(".02")*s,R(".36")) if s<=27 else R(".36")+R(".48")*(s-27)/37


test(f(3)<R(".03") and f(324)<R(".0899"),"major upper error")
test(R("4.75")*R(".09")**3*2*K*(Q+1)/18**3<R(".0044"),"cubic budget")
test(4*64**4==T and 2*20*Q*64**2<T and 2*64**2<z*t,"disjoint intervals")
loss=R(".025")/18+R(4100*20,T)
test((1-2*loss)**2*R(".319")>R(".315") and
     (1-R("6.4")*loss)**2*R(".129")>R(".124"),"two energy bounds")
penalty=lambda x:R("3.6")*(x+R(".000001"))
s0=R("12.25")
test(penalty(R(".025"))<d(1) and penalty(R(".03"))<d(R("1.7"))
     and penalty(f(6))<d(R("1.7")) and penalty(f(2*s0*s0))<d(s0)
     and R("3.6")*R(".09")<d(s0), "major charge")
test(U/(2*pi*K)<R(".157") and R("8.7")**2<4*K
     and R(".09")+R(".157")<d(R("8.7")),"principal and X<=324")
test(U*R("2.41")<46 and 4*U*R("2.41")<98*R("1.86"),"principal by s")
test(R("6.4")*Q<1223 and 324>2*12**2 and
     max(f(x)+R(46,x) for x in (324,1223))<R(".27")<d(12),
     "q<=Q on larger X")
test(R("13.7")**2<192 and 27<2*R("13.7"),"larger q endpoints")
for j,k,p,ends in [(1,R(2),46,("13.7","14","27","64")),
                   (2,R("1.6"),98,("27","64"))]:
    for s in map(R,ends):
        val=max(R(".03"),f(k*s*s))+p/s**2
        test(val<d(s),("local charge",j,s))
        print("j, s, upper value in millionths", j, s, 1+(10**6*val).__floor__())

# Singular and power bounds.
test(Q>=105 and Q>=5*37 and R(1,40**2)<R(".705")/28**2,"truncation cutoff")
test(2**28<11*13*17*19*23*29*31,"six costs")
test(R(".68359375")-sum(R(".705")/(p-1)**2 for p in (11,13,17,19,23,29))
     > R(".664"),"odd model")
test(4*R(".664")/e_hi**2-R(Q+1,216*K*K)-R(64*(Q+1),T*T)>R(".3569"),
     "model after tails")
test(22**6<2**27 and 11000**2<2**27
     and 27*u2*(R(1,44)+R(1,11000))<R(".43"),"powers beyond squares")
test(exp_lower(R(1,2))*R(".607")>1 and u2*R("1.607")<R("1.12"),"weighted squares")
test(3*R(".472")*R("1.55")*ceil_root(2)*b<R(".007"),"proper powers")
print("local, singular and power bounds pass")


def credit(D,j):
    k=R("8.5")*j*j
    F=lambda y,side:2*y*narrow_log(R(y,j))[side]-R(".63")*y+k/y
    terminal=2*narrow_log(R(64,j))[0]+R("1.37")-k/64**2
    return ((D-d(64))*terminal
            + R(".02")*(2*j+F(14,0)-F(2*j,1))
            + R(".48")/37*(F(64,0)-F(27,1)))


for row in ("18.2 12.89 1.138 .471 8.41 6.90 .812 .434 1.127 1.138",
            "18.72 12.26 1.112 .472 8.16 6.68 .800 .428 1.106 1.112"):
    u,A,D,C,G1,G2,s,a,b0,d0=parse(row)
    test(max(s,a,b0,d0)<=D,"roundings")
    test(R(".29")+(c/2+v)*ceil_root(A/5)+R(".0422")<s,"small X")
    coeff=c*(R(".5")-R("1.68")/u)+v
    test_sharp(t/5,R("1.5")*u,coeff*ceil_root(A/5)+R(".007"),a)
    test_sharp(t*z,R("1.5")*u,coeff*ceil_root(A*z)+R(".007"),b0)
    test((c/2*(R(".5")-R(".52")/u)+v/2)*ceil_root(w*A)+o<d0,"even X")
    test((R("1.0018")*(u+R(".347"))-R(".99")*R("1.469"))/(2*u)<C,"energy")
    test(d(64)<D and credit(D,1)>G1 and credit(D,2)>G2,"energy comparisons")
    print("two lower credits in millionths", *(int(10**6*credit(D,j)) for j in (1,2)))
    margin=R(".3569")-R(".0044")-R(".007")-D*C+(R(".315")*G1+R(".124")*G2)/u
    test(margin>R(".002"),"triple margin")
    print("U, margin",u,margin)
test(100*e**2*R(".002")>4*R(".7")**3,"coefficient 100")
print("all bounds pass")
