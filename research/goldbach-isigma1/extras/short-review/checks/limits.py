"""TG-SR02--04. Exact one-sided arithmetic for the 4096-bit lemma."""
from math import gcd, isqrt, prod
from fractions import Fraction as F

def prime(x):
    return x >= 2 and all(x % d for d in range(2, isqrt(x) + 1))

def cover():
    W = 7560
    B = 16 * W
    H = 120120
    X = 2 ** 26 - 1
    assert (isqrt(8191), isqrt(B), isqrt(X)) == (90, 347, 8191)
    primes = [i for i in range(3, 8192, 2) if prime(i)]
    assert len(primes) == 1027
    small = [i for i in primes if i <= 347]
    shift = [i for i in small if i <= 173]
    assert (len(small), len(shift)) == (68, 39)
    A, M = prod(small), prod(primes)
    assert M < 2 ** (13 * 1027)
    # Explicit sums and trial division independent of the bit shifts.
    assert set(range(6, W + 1, 2)) <= {x + y for x in primes for y in shift}
    D = [i for i in range(1, 464) if gcd(i, W) == 1]
    assert len(D) == 107
    orders = []
    tests = turns = 0
    for i in range(1, 16):
        left = set(range(i*W + 2, (i+1)*W + 1, 2))
        for d in D:
            p = i * W - d
            tests += 1
            assert 347 < p < B and prime(p) == (gcd(p,A) == 1)
            if not prime(p):
                continue
            turns += 1
            left.difference_update(p + q for q in primes)
            if not left:
                orders.append(d)
                break
        assert not left
    assert orders == [317,299,401,319,463,407,359,391,361,389,433,439,421,451,289]
    assert (tests, turns) == (1321, 526)
    D = [i for i in range(1, 104) if gcd(i,H) == 1]
    assert len(D) == 22 and X == H*558 + 81903
    anchor = [3]
    for i in range(1, 559):
        for d in D:
            p = i*H + d
            tests += 1
            assert 8191 < p < X and prime(p) == (gcd(p,M) == 1)
            if prime(p):
                anchor.append(p)
                break
        assert len(anchor) == i + 1
    assert all(0 < y-x <= B-2 for x,y in zip(anchor, anchor[1:]))
    assert 4 <= X-anchor[-1] <= B and tests == 3152
    print("cover", tests, turns, M.bit_length(), "max gap", max(y-x for x,y in zip(anchor,anchor[1:])), "remainder", X-anchor[-1])

# Upper and lower bounds for square roots, ninth tenths powers and logarithms.
# All endpoints below are positive except that log(1) is zero.
S = 10 ** 12
def rt(x):
    z = F(x) * S**2
    a = isqrt(z.numerator // z.denominator)
    return F(a+1,S)
def recip_rt(x):
    return rt(F(1)/x)
def pw9(x):
    a, b = 0, S * (int(x)+1)
    z = F(x)**9 * S**10
    assert 0 < z < b**10
    while b-a > 1:
        m = (a+b)//2
        if m**10 < z:
            a = m
        else:
            b = m
    return F(a,S)
def logpair(x):
    x = F(x)
    assert x >= 1
    k = 0
    while x >= 2:
        k += 1
        x /= 2
    def seq(x):
        # 20 terms for 2*atanh(v), tail bounded by 2v^41/(1-v^2)
        v = (x-1)/(x+1)
        l = 2 * sum(v**j/j for j in range(1,40,2))
        return (l, l + 2*v**41/(1-v**2))
    return tuple(k*a+b for a,b in zip(seq(F(2)),seq(x)))
def lg(x):
    return logpair(x)[1]
def lo(x):
    return logpair(x)[0]
def exlo(x):
    t = y = F(1)
    assert x >= 0
    for i in range(1,51):
        t *= F(x) / i
        y += t
    return y
def up(x):
    # Upward rounding for positive upper bounds printed at 1e-8.
    return (x * 10**8).__ceil__()

cover()
p, P = map(F, ("3.14159","3.14160"))
e, c, v = F("2.71829"), F(".595"), F(".00172")
L, U = F("17.32"), F("18.03")
T = 2**25
Q, K = 155, 14
assert 25*lo(2)>L and 26*lg(2)<U
assert T > 5792**2 and 25*lg(2)<F(".003")*5792 and (25*lg(2))**2<F(".052")*5792
assert F(T,66)>700**2
assert 15*c+F(35,700**2)+(F("3.5")*lg(700**2)+23)/700<10
assert T >= 2*4000**2 and 10 < F(".015")*700
assert F("5.06")**2 < 26 and F("5.06")*8192 < 60000
assert F("1.62")*5792 > 9300
assert 2*F("3.142") * rt(F(1,3)) < F("5.06")**2/4
for t in [F("1.62")**2, 2*F("3.142")*rt(F(1,3))]:
    assert t+F("3.142")**2/t < F("5.06")**2/4
assert 4*K*Q**2 < T and 2*(4+K)*Q*4096<T and 4*1024*4096<T
assert 7*F(".003")**2*(1+1/L) < F(".00007")
assert (F("1.7")*(1+1/L)+F("3.5")+23/L+35*F("1.62")/L)/5792<v
assert F("2.2")*(9*lg(9300)+45)/9300<F(".032")
assert F("2.6")/(F(".65")**2-F(".25")) < F("15.1")
assert 32*c*F(".003")<F(".0572")
assert F("15.1")*c*F(".003")<F(".027")
assert 3*5*7*11*13 > 4096 and F(3*5*7*11,2*4*6*10)<F("2.41")
assert F(".027")*F("2.41")<F(".069") and F(".027")*F("1.5")<F(".043")
assert lg(F("1.62"))<F(".49") and lg(F("5.06"))<F("1.625")
assert F(".0572")*recip_rt(rt(F(".2")*5792)-F(1,S))+F(".00007")<F(".010")
assert U/(2*p*K)<F(".205") and F("1.5")*U/pw9(156)<F(".29")
assert Q**2+(2*K*P*35/16)**2<248**2 and 2*U/T<F(".000002")
assert F("4.75")*F(".1")**3*2*K*(Q+1)/L**3<F(".0041")
assert lo(F(2)*p/F(".665"))>F("2.17")
assert lo(F(2)*p/F("2.15"))+1/(2*F("2.15"))+1/F("1.15")>F("2.17")
print("static inequalities OK")


def f(X,z=".069",g="2.17"):
    return F(".052") * rt(X) * (c/L * max(0,lg(X)-F(g))+v) + F(z)*recip_rt(X)+F(".00007")
for x in (F(1),F("25.2")):
    assert f(x,".027","1")<F(".0275")
assert f(F(100),".027","1")<F(".07")
assert max(f(3),f(248)) < F(".09992")
assert f(7)<F(".027") and max(f(3,".043"),f(7,".043"))<F(".027")
assert F("3.6")*(F(".0275")+F(".000002"))<F(".10")
assert F("3.6")*(max(f(F("1.87")*4**2),F(".027"))+F(".000002"))<F(".100")
assert F("3.6")*(max(f(F("1.87")*11**2),F(".027"))+F(".000002"))<F(".337")
assert F("1.87")*4096<7660 and 7660<F("1.62")*5792
assert F("7.4")**2 < 4*K and F(".205") < F(".10")+F(".26")*F("3.4")/7
assert U*F("2.41")<44
assert max(f(3),f(156))+3*F(".205") < F("1.1")
assert f(156)+F(132,156)<F(".918")
assert f(7660)+F(132,7660)<F("1.085")
print("major E at sqrt(248), minor at sqrt(156),sqrt(7660) upper (1e-8)",up(f(248)),up(f(156)+F(132,156)),up(f(7660)+F(132,7660)))
assert 1/(2*P**2)-1/(24*p**4)-1/(8*p**2)>F(".0374")
def atan0(x):
    return x-x**3/3
def atan1(x):
    return atan0(x)+x**5/5
assert F(1,4) + atan0((p-2)/(p+2))/P > F(".319")
assert F(1,4) + atan1((P-2)/(P+2))/p < F(".32")
assert F(1,2) - 1/(2*p**2)>F(".449")
for j,r,b,t in [(1,"1.87",".314",".319"),(2,"6.4",".125",".129"),(4,"25.2",".034",".0374")]:
    r = F(r)
    assert 1+(P*j**2/2)**2<r**2
    a = 1-r*(F(".0275")/L+F(4096*20,j**2*T))
    assert a>0 and F(t)*a**2>F(b)
assert F(1,2)+lo(2)+lo(3)/6>F("1.37")
def credit(j,D):
    def anti(y,logbound):
        return 2*y*logbound(y/j) - F(".63")*y + F("8.5")*j**2/y
    k = max(F(4),F(5*j,2))
    base = 2*lo(F(64,j))+F("1.37")-F("8.5")*j**2/64**2
    return (D-F(".36"))*base + F(".26")/7*(2*(k-4)+anti(F(11),lo)-anti(k,lg))
assert prod([11,13,17,19,23,29,31])>2**27
assert Q>=105 and Q//31>=5 and F(1,36**2)<F(".705")/28**2
assert F(3,4)*F(15,16)<F(".705")
assert F(3,4)*F(15,16)*F(35,36)-F(".705")*sum(F(1,(i-1)**2) for i in [11,13,17,19,23,29])>F(".664")
assert 4*F(".664")/e**2-F(Q+1,216*K**2)-F(64*(Q+1),T**2)>F(".3557")
assert (F(".607")+F(".393")/2)*lg(4)<F("1.12")
assert exlo(F(".5"))*F(".607")>1
assert 2**26 > 20**6 and (F(1,40)+F(1,8192))*26*lg(2)<F(".46")
assert 3*F(".471")*F("1.58")*rt(2)*F(".003")<F(".0095")
print("interval, singular and proper power inequalities OK")
for row in [
    ("17.32","17.55","15.61","1.255",".470","10","8.27","6.68",F(21143,7020000)),
    ("17.55","18.03","14.67","1.220",".471","9.66","7.98","6.44",F(143411,45075000)),
]:
    t,U,A,D,C,g1,g2,g4,score = map(F,row)
    assert t**4/exlo(t/2)<A
    assert (F("1.0025")*(U+F(".347"))-F(".985")*F("1.469"))/(2*U)<C
    m0 = F(".29")+(c/2+v)*rt(F(".2")*A)+F(".0573")
    def mm(x):
        return F("1.5")*U/pw9(5792*x)+(c*(F(".5")-F("1.68")/U)+v)*rt(A*x)+F(".010")
    m3 = (c*(F(".5")-F(".51")/U)+v)*rt(F("5.06")*A)/2+F(".00007")
    m = [m0,mm(F(".2")),mm(F("1.62")),m3]
    print("minor upper (1e-8)",*(up(x) for x in m))
    assert max(m)<D
    gs = [credit(j,D) for j in (1,2,4)]
    assert all(x>y for x,y in zip(gs,[g1,g2,g4]))
    print("credit lower (1e-8)",*(int(x*10**8) for x in gs))
    assert F(".3557")-F(".0041")-F(".0095")-D*C+(F(".314")*g1+F(".125")*g2+F(".034")*g4)/U==score
    assert score>F(".0029")
    print("score",score)
assert 100*F("2.71828")**2*F(".0029")>4*F(".7")**3
print("all rational comparisons passed")
