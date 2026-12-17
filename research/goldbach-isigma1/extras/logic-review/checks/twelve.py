"""TG-LG16. Additional comparisons for d^2<=12N at 2^26."""
from fractions import Fraction as F
from math import isqrt

scale = 10**10

def lower_sqrt(x):
    t = x * scale**2
    return F(isqrt(t.numerator // t.denominator), scale)

def upper_sqrt(x):
    return lower_sqrt(x) + F(1, scale)

def upper_reciprocal_power(x):
    a, b = 0, scale
    assert x > 1
    while b > a+1:
        k = (a+b)//2
        if k**10 * x**9 >= scale**10:
            b = k
        else:
            a = k
    return F(b,scale)

def log_bounds(x):
    assert x >= 1
    k = 0
    while x >= 2:
        k += 1
        x /= F(2)
    def partial(v):
        return 2*sum(v**j/j for j in range(1,32,2))
    y = k*partial(F(1,3))+partial((x-1)/(x+1))
    return y, y + (k+1)*3*F(1,3)**33

def ln(x):
    return log_bounds(x)[0]

def lg(x):
    return log_bounds(x)[1]

def up(x):
    return (10**8*x).__ceil__()

c, v, L, b, x, z = map(F, (".595",".00172","17.32","3.142","1.65","5.19"))
smax = 2*b / lower_sqrt(F(3))
assert x**2 < 2*b / upper_sqrt(F(3)) and smax<6
for s in [x**2, smax]:
    assert s/4+b*b/s < 6
    assert 6*s>b*b
    h = max(s+b*b/s, 6+4*s-4*lower_sqrt(6*s-b*b))
    assert 4*h < z*z
    print("s, even bound squared (upper, 1e-8)",up(s),up(4*h))
assert z * 8192 < 60000 and x * 5792 > 9300
assert lg(x)<F(".51") and lg(z)<F("1.65")
assert (2*lg(F(4))+35)*z/4 < 35*x
U0 = (F("1.7")*(1+1/L)+F("3.5")+23/L+35*x/L)/5792
assert U0<v
print("common allowance (upper, 1e-8)",up(U0))
a, A, b, B = map(F,("1.26","1.31","1.3","1"))
for p in (3,5):
    a,A = a+(a-A+ln(F(p)))/(p*(p-1)),A+(A-a+lg(F(p)))/(p*(p-1))
    b,B = b+(b+p*B)/(p-1), B+(B+p*b)/(p-1)
assert a>F("1.51") and b<F("8.7")
for row in [
    ("17.55","15.61","1.273",".470","10.33","8.57","6.93",F(12001,3900000)),
    ("18.03","14.67","1.236",".471","9.97","8.26","6.67",F(770629,225375000)),
]:
    U,A,D,C,g1,g2,g4,score = map(F,row)
    def middle(y2):
        return F("1.5") * U * upper_reciprocal_power(5792*y2) + (c*(F(".5")-F("1.66")/U)+v)*upper_sqrt(A*y2) + F(".010")
    hi = (c*(F(".5")-F(".488")/U)+v)*upper_sqrt(A*z)/2 + F(".00007")
    vals = [middle(F(".2")),middle(x), hi]
    assert max(vals)<D
    print("minor estimates (upper, 1e-8)", *[up(x) for x in vals])
    def gain(j):
        k = max(F(4),F(5*j,2))
        def J(y,l):
            return 2*y*l(y/j)-F(".49")*y+F("8.7")*j**2/y
        return (D-F(".36"))*(2*ln(F(64,j))+F("1.51")-F("8.7")*j**2/64**2)+F(".26")/7*(2*(k-4)+J(F(11),ln)-J(k,lg))
    g = [gain(j) for j in (1,2,4)]
    assert all(x>y for x,y in zip(g,[g1,g2,g4]))
    print("gains (lower, 1e-8)",*[int(x*10**8) for x in g])
    assert F(".3557")-F(".0041")-F(".0095")-D*C+(F(".314")*g1+F(".125")*g2+F(".034")*g4)/U == score
    assert score>F(".003")
    print("normalized margin",score)
print("all comparisons passed")
