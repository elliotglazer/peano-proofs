"""TG-S13. Recheck all common tests, then the optional 12N substitution."""
from pathlib import Path
from runpy import run_path
from hashlib import sha256
from fractions import Fraction as R

base = Path(__file__).with_name("margins.py")
if sha256(base.read_bytes()).hexdigest() != "a800fb4d3cc0fbb466b95d740811dbcf5b999c470ad8a229c7690145e6546b38":
    raise ArithmeticError("Unexpected base comparisons.")
m = run_path(str(base))
test, test_sharp, parse = [m[key] for key in ("test","test_sharp","parse")]
log, up, root, down = [m[key] for key in ("narrow_log","upper","ceil_root","floor_root")]
c,t,T,v,o = [m[key] for key in ("c","t","T","v","o")]
rho,z,w = parse("3.142 1.65 5.19")
test(root(2*T*24)<60000 and 324<z*t and 8192<z*t, "moduli and local applications")
test(z*z<2*rho/root(3),"gap interval")
for lo,hi in [(z*z,z*z),(2*rho/root(3),2*rho/down(3))]:
    test(6*lo>rho*rho and hi<6 and rho*rho/lo+hi/4<6,"first two vectors")
    # The square-root inequality for the far sign is checked by squaring.
    y=6+4*hi-w*w/4
    test(0<y and y*y<16*(6*lo-rho*rho),"far companion")
    test(rho*rho/lo+hi < w*w/4,"near companion")
test((R("1.7")*19/18+R("3.5")+R(23,18)+35*z/18)/t<v
     and (2*up(4)+35)*w/4<35*z, "new vertical cap")
test(z*t>13500 and log(13500)[1]<10 and R("2.2")*135/13500==R(".022"),
     "tighter Euler")
test(up(z)<R(".51") and up(w)<R("1.648"),"logarithmic deductions")
test(R(8,3)-up(4)-R(1,96)>R("1.26") and 2-log(2)[0]<R("1.31")
     and 3*up(R(3,2))<R("1.3"),"odd harmonic mean")
a,b,A,B = parse("1.26 1.3 1.31 1")
for p in (3,5):
    a,A,b,B=(a+(a-A+log(p)[0])/(p*(p-1)), A+(A-a+up(p))/(p*(p-1)),
             b+(b+B*p)/(p-1), B+(B+b*p)/(p-1))
test(a>R("1.51") and b<R("8.7"),"odd harmonic envelope")
print("companion and harmonic checks pass")


def credit(D,j):
    # Keep the coefficient of every term visible.
    F=lambda y,i:2*y*log(R(y,j))[i]-R(".49")*y+R("8.7")*j*j/y
    dF=2*log(R(64,j))[0]+R("1.51")-R("8.7")*j*j/64**2
    return ((D-R(".84"))*dF+R(".02")*(2*j+F(14,0)-F(2*j,1))
            +R(".48")/37*(F(64,0)-F(27,1)))


for s in ("18.2 12.89 1.155 .4705 8.724 7.179",
          "18.72 12.26 1.128 .4714 8.459 6.952"):
    u,A,D,C,G1,G2=parse(s)
    test((R("1.0018")*(u+R(".347"))-R(".99")*R("1.469"))/(2*u)<C, "new energy")
    for x in (R(".2"),z):
        test_sharp(t*x,R("1.5")*u,(c*(R(".5")-R("1.66")/u)+v)*root(x*A)+R(".007"),D)
    test((c/2*(R(".5")-R(".50")/u)+v/2)*root(w*A)+o<D,"even comparison")
    test(credit(D,1)>G1 and credit(D,2)>G2,"two integrated weights")
    lower=R(".3569")-R(".0044")-R(".007")-D*C+(R(".315")*G1+R(".124")*G2)/u
    test(lower>R(".0019"),"new margin")
    print("U, two lower credits in millionths, margin",u,
          *(int(10**6*credit(D,j)) for j in (1,2)),lower)
test(100*R("2.71828")**2*R(".0019")>4*R(".7")**3, "count")
print("12N substitution passed")
