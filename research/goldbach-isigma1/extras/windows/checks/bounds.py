"""TG-W04. Rational endpoint checks for the energy reservation.
No values of L-functions or of trigonometric functions are sampled.
"""
from fractions import Fraction as F


def ok(label, condition):
    if not condition:
        raise ArithmeticError(label)
    print("pass", label)


def upper_root(a,b):
    return F(a) < F(b)**2


e0,e1 = F("2.71828"),F("2.71829")
a0,a1 = F("3.14159"),F("3.14160")
t0 = 2**37
small = F(".00189")
scale = F(".000076")
delta = F(".0016")
p1,p2 = F(".3202"),F(".321")
tangent = F(".35")
ok("log tangent", F(".694")*(1+tangent+tangent**2/(2*(1-tangent/3)))<1)
ok("energy", F("1.001")*(1-tangent/30)<2*F(".495") and
       1/F(".693")+1<25)
eta = sum(F(1,(p-1)**2) for p in (11,13,17,19,23,29,31,37,41,43))
base = F(3,4)*F(15,16)*F(35,36)
ok("odd singular sum", (312//43>=7 and eta<F(".031") and
   base+F(1,4*16*36)<F(".685") and
   base-F(".685")*F(".031")-F(1,88)>F(".65")))
ok("proper powers", F(1,3)+F(4,2**19)<F(".34") and F(".34")*F(".0043")<F(".0015"))
ok("large-X gamma pair",
   F("2.12")-F(10,23)<F("1.69") and
   F("1.15")*e1**2 < 2*a0*(1+F(".31")+F(".31")**2/2+F(".31")**3/6) and
   F(".665")*e1**2<2*a0*F(".88"))
ok("totient by prime powers", 30**9<24**10 and 6**10>7**9 and
   all(p**9>(p-1)**10 for p in [2,3,5]))
ok("totient through 65536", 2*3*5*7*11*13*17>65536 and 6*5760>30030)
ok("minor small principal", 3**5<F(".23")**5*25**4 and
   3**5<F(".20")**5*30**4 and 1/(4*a0)<F(".08"))
for k,x,b in [(100,'.2','.013'),(1000,'2','.0023')]:
    ok("minor principal "+x, k*small<F(x) and 16<k**3*25**2*F(b)**4)
ok("normalized coefficients",
   F(".32")+F("3.5")*F("2.7")/350000+F("2.2")*scale<p1 and
   F("20.48")*scale<delta)
ok("scale intervals", F("26.5")**4<F(".9")*e0**13*F("1.25") and
    30**4<F(".25")*e0**15)
rows=[("1.18","26.5", (".486","1.54","1.785"), ".528"),
      (".9","30",     (".425","1.35","1.56"),  ".47"),
      (".25","0",     (".224",".708",".822"),  ".30")]
for k,(b,L,ps,D) in enumerate(rows):
    for i,(bound,pr,P) in enumerate(zip((".20","2","2.7"),
           (".2" if k==2 else ".23",".013",".0023"),ps)):
        C = p1-F(".64")*F("1.12")/F(L) if i==2 and k!=2 else p2
        ok("minor %d %d"%(k+1,i+1), upper_root(F(b)*F(bound),P) and
            F(pr)+C*F(P)+delta<F(D))

ok("rational intervals",
    2*65536**2<t0 and 62*65536*918<t0 and
    1+2*F("1.005")*30<62)
ok("window range", upper_root(1+4*a1**2,"6.4") and F("6.4")*65536<F("2.7")*350000)
ok("one center",
   upper_root(F("6.4"),(F(".0032")-delta)/(p2*small)) and
   (F(".0032")/25+F(65536*31,t0))*F("6.4")<F(".001"))
ok("central energy", F(".999")**2*(F(".5")-1/(2*a0**2))>F(".445"))
limits=[32,128,625,1024,2048,4096,16384,65536]
H=list(map(F,("4.76","1.4","1.6",".49",".68",".69","1.38","1.37")))
dc=list(map(F,(".05",".10",".19",".30",".25",".19",".25",".41")))
errs=list(map(F,(".0105",".019",".040",".051",".072",".100",".199",".395")))
principal=list(map(F,("0",".08",".08",".24",".176",".088",".044",".011")))
last = 0
for q,cap,err,pr in zip(limits,dc,errs,principal):
    near = (q<=1024)
    head = 0 if q<=32 else (F(".08") if q<=625 else (F(".24") if q<=1024 else F(180,last+1)))
    ok("window "+str(q),
      upper_root(F("6.4")*q,(err-delta)/(p2*small)) and
      (not near or F("4.5")*min(F(".042"),err+F(".0002"))<=cap) and
      head<=pr and (q<=32 or err+pr<=cap))
    last=q
ok("joint budgets",
   F("4.5")*F(".042")<F(".30") and
   F("2.5")*F(".042")**3*F("4.2")<F(".00078"))
ok("log correction", e1<F(".91")*3 and F(".04")*F("27.2")<F("1.09") and
   F(".03")*F("30.7")<F("1.09"))
for k,(_,L,ps,D) in enumerate(rows):
    direct = F("2.60")/e1**2-F(".0012")-F(".00078")-F(".0015")
    energy = F(".495") if k<2 else F(".507")
    room = direct-F(D)*energy
    if k<2:
        h = sum(c*(F(D)-d) for c,d in zip(H,dc))
        target_h = [F("4.49"),F("3.77")][k]
        ok("energy deductions "+str(k+1), h>target_h and min(F(D)-d for d in dc)>0)
        room += target_h*F(".445")/F(L)
    lower = F([".162",".17",".19"][k])
    logratio = F([".96",".97","1"][k])
    ok("prime count "+str(k+1), room>lower and lower*e0**2>4*(logratio*F(".694"))**3)
    print("lower comparison", room)

ok("negative control, no reserved energy",
   (direct-F(".528")*F(".495"))*e1**2<4*(F(".96")*F(".694"))**3)
ok("negative control, original energy with same reserve",
   (direct-F(".528")*F(".507")+F("4.49")*F(".445")/F("26.5"))*e1**2<4*(F(".96")*F(".694"))**3)
ok("negative control, ignoring smaller logarithms", F(".162")*e1**2<4*F(".694")**3)

