"""Exact comparisons for the two-piece credit argument. Python 3.8+."""
from fractions import Fraction as F


def need(test,msg):
    if not test:
        raise ArithmeticError(msg)


def read(line):
    return list(map(F,line.split()))


def reduced(lo):
    b=(lo-1)/(lo+1)
    value=2*sum(b**k/k for k in range(1,25,2))
    return value,value+2*b**25/(25*(1-b*b))


a2,b2=reduced(F(2))


def logs(x):
    x=F(x)
    need(x>=1,"log domain")
    i=0
    while x>=2:
        x/=2
        i+=1
    a,b=reduced(x)
    return a+i*a2,b+i*b2


def charge1(s):
    return F(".043")+F(".308")*s/27


def degree(s):
    return F(".351")*s/90


def shift(s):
    return F(".0093")+F(".0021")*s


def uniform(s):
    return F(".0093")+F(".0034")*s


def target(s):
    return max(degree(s),min(F(".351"),charge1(s)))


def testwave(m,a,g,k,extent):
    m,a,g,k=read(' '.join((m,a,g,k)))
    bound=F(".01")*(F(".607")*(a-g)/F("21.48")+F(".0013"))
    need(logs(extent)[1]<a and m*bound**2<k**2 and bound>0,
         ("wave",extent))


testwave("2","7.29","2.12",".0021",2*27**2)
testwave("2","10.4","2.12",".0034",2*128**2)
testwave("1.6","11.1","2.12",".0034",F("1.6")*200**2)
testwave("2","2.6","1",".0021",F("12.8"))
need(charge1(27)==degree(90)==F(".351") and degree(200)==F(".78"),
     "piece continuity")
for s in [0,27]:
    need(F("4.5")*(shift(s)+F(".0001"))<charge1(s),"small major")
need(8*F("21.48")>13**2 and 4*690<53**2,"minor within Q")
for s in [13,27,53]:
    need(uniform(s)+F(".08")<target(s),("minor radius",s))
for s in [F("21.48"),27]:
    need(shift(s)+F(".233")<charge1(s),("first segment",s))
for start,end,head in [(27,42,130),(42,90,280)]:
    for s in [start,end]:
        need(uniform(s)+F(head,s*s)<F(".351"),("plateau",s,head))
need(4*130<F("1.86")*280 and 2*F("21.48")>42,"outer head")
need(degree(90)/90==F(".0039"),"tail divided by s")
need(logs(2)[0]/2+logs(3)[0]/6+F(1,2)>F("1.02"),"intercept")
print("wave, endpoint, and harmonic comparisons passed")


def primitive(u,y,side):
    v=F(y,u)
    return 2*y*logs(v)[side]-F(".98")*y+F("8.5")*u*u/y


def credits(D,u,z):
    coeff=D-degree(z)
    need(coeff>0,"terminal charge")
    return (coeff*(2*logs(F(z,u))[0]+F("1.02")-F("8.5")*u*u/(z*z))
            +F(".308")/27*(primitive(u,27,0)-primitive(u,2*u,1))
            +F(".0039")*(primitive(u,z,0)-primitive(u,90,1)))


def display(t):
    return F(int(10**8*t),10**8)


rows=["21.7 .94 .493 7.94 6.92 .037 .646",
      "22.5 .91 .493 7.61 6.62 .0399 .6612",
      "26   .82 .494 6.65 5.70 .047 .665"]
for j,line in enumerate(rows):
    U,D,C,x,y,a,w=read(line)
    H=credits(D,1,128)
    G=credits(D,2,200)
    need(H>x and G>y,"credit")
    val=F(".3506")-D*C-F(".007")+(F(".3177")*x+F(".1277")*y)/U
    need(val>a and a*F("2.71828")**2>w**3,"count")
    if j==1:
        need(val<F(".04"),"rounding control")
    print("row",j+1,"credit floors",display(H),display(G),"normalized",val)

# Larger N optionally retaining coefficient four alone.
need(F("2.55")*F("1.18")<F("1.735")**2 and 100*F(".00189")<F(".2")
     and F(".26")+F(".3048")*F(".486")+F(".0093")<F(".42")
     and F(".486")**2>F(".2")*F("1.18")
     and 2**4<F(".013")**4*100**3*25**2
     and F(".013")+F(".3048")*F("1.735")+F(".0093")<F(".56")
     and F(".3506")-F(".56")*F(".501")-F(".007")>F(".063")
     and F(".063")*F("2.71828")**2>F(".694")**3,"larger range")

# Optional shorter critical bound when the full exclusion is used.
def e6(t):
    v=F(1)
    for i in range(6,0,-1):
        v=1+v*t/i
    return v


x,l,p,A=read(".4 .65 3.1416 .605")
need((F(".6")*x)**2<F(".06") and
     2*(1+F(".98")*F(".6"))**2-(F(".98")*F(".6"))**2>F("4.55") and
     2*(F("1.57")-F(".02")*F(".6"))**2>F("4.55") and
     4*(F("1.57")-F(".02")*F(".6"))*F(".48")>F(".98")**2 and
     F(".5")-F(".6")**2/24>F(".48"),
     "quadratic")
need(2>F("4.55")*l*l and p*(l*l+x*x)**2<
     4*l*l*A*A*(1+F("4.55")*x*x) and
     p*(l*l+x*x)**2<2*l*l*A*A*e6(F("1.55")*x)**2 and
     p*max(l*l,F("3.52")/e6(F("1.75")))**2<8*l*l*A*A,"critical .605")
loss=(F(26,400)+F("1.27")**2/2)*F(".7")**2
need(A/(1-loss*F(".21")**2)>F(".607") and
     A/(1-loss*F(".075")**2)<F(".607"),"strip-loss sensitivity")
print("larger range, optional critical comparison and negative controls passed")


# Shorter quartic bound at the same critical constant as the bounded note.
x,y,p0=read(".56 .8 .93")
m,q0=read("1.57 .47")
need(1-(x*y)**2/3>p0 and F(".5")-y*y/24>q0,"angle comparison")
lead=2*m*q0-F("1.5")*p0*p0
need(lead>0 and m*m-(2*m*(1-p0))**2/(4*lead)>F("2.39"),
     "completed quadratic")
a2,a4=read("4.75 3.7")
pp=y*p0
need(2*(1+pp)**2-pp**2>a2 and F(2,3)*(1+pp)*(1+3*pp)>a4
     and 2*F("2.39")>a2 and F(2,3)*F("2.39")**2>a4,
     "uniform coefficients")
need(a2-2*l*l*a4>0 and all(p*(l*l+t*t)**2<
     4*l*l*F(".595")**2*(1+a2*t*t+a4*t**4) for t in (0,x)),
     "short quartic endpoints")
need(p*(l*l+x*x)**2<2*l*l*F(".595")**2*e6(F("1.5544")*x)**2 and
     p*max(l*l,F("3.52")/e6(F("1.75")))**2<8*l*l*F(".595")**2,
     "short quartic other ranges")
print("shorter quartic comparison passed")

