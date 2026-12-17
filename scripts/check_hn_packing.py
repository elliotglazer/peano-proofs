"""Exact arithmetic checks for Local packing and the density of monochromatic unit pairs."""
from fractions import Fraction as F
from math import factorial, isqrt
from itertools import combinations, permutations, product

def chk(label, *claims):
    for i, ok in enumerate(claims):
        if not ok:
            raise ArithmeticError((label, i + 1))
    counts[label] = counts.get(label, 0) + len(claims)

def neg(label, claim):
    try:
        chk(label, claim)
    except ArithmeticError:
        return
    raise ArithmeticError("negative control accepted: " + label)

def q(n): return F(1, 1 << n)
def ceil_log(n): return (n - 1).bit_length()

counts = {}
pilo, pihi = F('3.14'), F(22,7)
# Machin's identity: 4 atan(1/5)-atan(1/239)=pi/4,
# by Gaussian multiplication, with angle between 0 and pi/2.
def atanrec(x, n):
    return sum(F((-1)**j, (2*j+1)*x**(2*j+1)) for j in range(n))
chk("angles", pilo < 16*atanrec(5,6)-4*atanrec(239,5),
    16*atanrec(5,5)-4*atanrec(239,6)<pihi,
    2*(F(1,3)+F(1,81)+F(1,5*3**5)/(1-F(1,9)))<F('.694'))
A=200000; v0=3200000; K0=78125000; J=16*K0
t=448; m=t+156; chi=m+9; e3=chi+33+3; tau=e3+10
rows=[]
for e in (12,e3):
    be=121+2*e
    lg=268+3*e+ceil_log(7+be)
    rows.append((e,110+e,be,lg,823+e))
chk("row table",rows==[(12,122,145,312,835),(649,759,1419,2226,1472)])
def families(growth):
    D=64; fam=[]
    for j,n in enumerate((13,rows[0][3]+1,rows[1][3]+1)):
        if j==2:
            J1=275+fam[1][3]+6*rows[0][2]
            N=48+2*(J1+44)
        else: N=(70,n)[j]
        rho=D+N+growth*(1+n)
        D=420+2*rho+n
        fam.append((N,n,rho,rho+6,D))
    return fam
fam=families(22)
chk("local counts",fam==[(70,13,442,448,1317),(313,313,8538,8544,17809),
    (19514,2227,86339,86345,175325)], (4004<<19)+2<2**31,
    115*4+7600<2**13,115*2**62+2**38<2**70,
    2**2226+4*27<2**2227,4006//2<2**11,
    27*2**34+1<2**48)
neg("extra ratio",families(23)==fam)
J0=275+fam[1][3]+360
J1=275+fam[1][3]+6*rows[0][2]
J3=275+fam[2][3]+6*rows[1][2]
sep=J1+44; df=chi+3+J3+20
r=14+chi+16+m+fam[2][3]+J3
Rv=10+max(fam[2][4],r)
chk("radii", (m,chi,tau)==(604,613,659),
    (J0,J1,J3)==(9179,9689,95134),
    (sep,df,r,Rv)==(9733,95770,182726,182736),
    sep>40+32+16+m, fam[1][-1]>sep+4, r>=max(J0-6,J1-2,J3-2,
    130+chi+J3,df,m+J3-2,t+4,fam[2][3]+4))
hstar=8*v0+7*1726+15*(2219+r)+53*K0
estar=hstar+90*A
u=estar+26
chk("depth",hstar==4169011257,estar==4187011257,u==4187011283,
    15*A<v0-13,1010+2*(v0-13)-90*A<-20,
    2*(15+26+7*A)<v0-13, 2*(21+r)+4<2*A,
    Rv+100+64+ceil_log(1+hstar)<A,
    20*J*16<2**100,3*df+20<90*A,2*r+100<8*A)
chk("sample", 3+2*A+20+A<10*A,6+4*A+A<10*A,
    8-18*A+2 < -16*A,20+(68-90)*A+2< -16*A,18+(12-90)*A+2< -16*A)
chk("retention", F(1,3*K0)+q(16)<q(12),
    80*q(2233)+25*q(128)+5*(4*(F('.6525')+q(12)))**4/240+q(20)<F(31,32),
    F('.349')+F('.6525')-1-q(10)-17*q(16)>q(13),
    (1-3*F('.1005'))/2 - F('.349') == F(1,4000)>q(12))
H0 = 30+64+ceil_log(1+hstar)+100+Rv+2*(tau+3); H=184300
t0=747; gaps=[40*3**j for j in range(9)]; knots=[797]
for d in gaps: knots.append(knots[-1]+d)
C = knots[1]+sum(F(6*e,d-15) for d,e in zip(gaps,gaps[1:]))
B=F('.1005')-q(16)-F(48,J)-q(12)-10*q(20)-8*q(18)
s=F(63,64)*F('.10019')
g=(s+s*s/2+s**3/3)/F('.694')
def upper(c): return c*H/J+48*(q(16)+q(14)/25)+6*q(69)
chk("entropy", H0==184286<=H, 65-t0+tau+3==-20,
    t0+32+18==knots[0],knots[-1]==394437,
    H+t0-knots[-1]<-144,H-30+36-90*A< -144,
    B>F('.10019'), C<996, g>F('.1495')>F('.148')>upper(F(996)))
neg("excess entropy",g>upper(F(1100)))
chk("weak tail",F(1,2**8)*2/32+F('.00335')<F('.0036'),
    F('.694')*9/(32*pilo**3)<F('.00631'),
    1+57+F(451,2)<512,2**17*(q(48)+284*q(57))<q(30),
    2**27*(2**48+284*2**57)<2**94,6*2**94*q(128)<q(31),
    3*(2*q(30)+q(31))<q(26))
for area,thresh in [(13,7600),(49,2**15)]:
    chk("Bessel", thresh*(F('.00335')**2-area*q(26))>area*F('.00631'))
chk("P test", 2*F('.241')/32>4*(F('.0037')+q(40)),
    2*F('.242')+2*(2**8+2**10)*q(151-132)<F('.499'),
    4*q(16)+q(8)<F('.01'),
    F('.01')+(F('.01')+F(3,32))/F('.99')<(F('.99')-F(3,32))/6,
    F(1,8)+4*q(16)+(F('.01')+F(3,32))/F('.99')<(F('.99')-F(3,32))/3,
    t+151+4+3==m+2, 2*(2*pilo/100-q(10))/18>F('.006'))
chk("binary and masks",max(J0,rows[-1][-1])<=2**16,
    56-145+1<-40,2**18*(1+2**18)*max(q(145-65),q(75-18))<q(20),
    q(21)+40*q(8)+2*pihi*55/1024+20*pihi*q(10)+q(100)<1,
    6*(F(3,8)+2+51*q(36)+q(100))*q(9)<q(2),
    8*2**20*q(33)+q(100)<q(8),64*q(33)+q(100)<q(8),
    32*q(16)+2*q(24)+4*q(600)+5*q(12)<F('.006'))
# Adjacent proper words and the two auxiliary finite classifications.
P=list(permutations('UVX'))
W=[w for w in product('UVX',repeat=6) if all(w[i]!=w[i-1] for i in range(6))]
def swap(w,t): return any({a,b}==set('UV') for a,b in zip(w,t))
for n in range(1,7):
    for group in combinations(P,n):
        if not any(swap(w,t) for w,t in combinations(group,2)):
            chk("rigid slot",any(len({w.index(x) for w in group})==1 for x in 'UV'))
for p in P:
    w=p+p
    for t1 in W:
        if all(w[j]=='X' or w[j] not in (t1[j-1],t1[(j+1)%6]) for j in range(6)):
            chk("persistence",w==t1)
for word in product((-1,1),repeat=6):
    if sum(word)%5==0:
        chk("pentagon",sum(word)==0,
            sum(word[j]==word[j-1]==word[j-2] for j in range(6))<=2)
# Growth and the bands. Use b/lambda <= 2^-76 in the dimensionless bounds.
nubs=[]
for N,n,rho,t,Dnext in fam:
    nub=80+2*(rho+14)+1+n
    nubs.append(nub)
    chk("growth",Dnext>t+1,nub+241<=Dnext,Dnext>rho+6+420)
ga=q(13); rr=q(64); da=ga*rr/2
chk("coarse area", max(nubs)==175014<A,7*A>3*A+160,256*20*(rr+3*q(100))<q(51),
    100585*q(51)+2**34*q(200)<pilo/4096,3*q(22)<q(20)<q(15),
    F(3,2)*ga-(F(3,2)*ga)**3/6>F(7,5)*ga,
    4*da+4*da**2+(F(7,8)*rr)**2<F('2.8')*(1-2*da)*F(7,8)*rr*ga,
    2*2**18*q(22)+q(80)<F('.126'),
    4*F('.126')/16<F(1,2),2**30*2*da<ga/8,
    2**30*16*rr<F(1,100), 2**30*2*da+100*da<ga/4)
neg("less growth",2*2**18*q(21)<F('.126'))
chk("reach",F('.2')+F('1.01')*F('1.36')*F('.36')<F('.7')<F('.89'),
    F('1.25')/(F('1.01')*F('1.61'))>F(3,4),
    F('1.01')*F('1.25')/F('.89')<F(3,2),
    F('2.5')/16+q(70)<F('.2'),
    (1+2+F(4,3))/F('.8')<6<1/F('.126'),
    2*F('.126')/F('.8')<F('.34'),
    q(76)+F('.34')<F('.36'),
    q(76)+3*F('.17')*(q(76)+F('.34'))<F('.2'),
    53*q(17)<1,1000*q(17)<1)
# Rational enclosure of seven spindle images.
class I:
    def __init__(self,l,r=None):
        self.l=F(l)
        self.r=self.l if r is None else F(r)
    def __add__(self,y):
        v=ival(y);return I(self.l+v.l,self.r+v.r)
    __radd__=__add__
    def __neg__(self):return I(-self.r,-self.l)
    def __sub__(self,y):return self+-ival(y)
    def __rsub__(self,y):return ival(y)+-self
    def __mul__(self,y):
        v=ival(y)
        z=[a*b for a in [self.l,self.r] for b in [v.l,v.r]]
        return I(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(self,y):
        v=ival(y)
        if v.l<=0:raise ArithmeticError("interval division")
        return self*I(1/v.r,1/v.l)
def ival(y):return y if isinstance(y,I) else I(y)
def root(d,N):
    B=10**12
    chk("square roots",N==isqrt(d*B*B))
    return I(F(N,B),F(N+1,B))
s3=root(3,1732050807568);s11=root(11,3316624790355)
X=[(I(0),I(0))]
for sign in (-1,1):
    a=s11/2;b=I(sign)/2
    X.append((a,b))
    for t in (-1,1):X.append((a/2-t*b/(2*s3),b/2+t*a/(2*s3)))
R=F(1000**2-321**2,1000**2+321**2)
T=F(642000,1000**2+321**2)
chk("isometry",R*R+T*T==1)
for x,y in X:
    a=F(-1285,1000)+R*x-T*y;b=F(191,1000)+T*x+R*y
    d=a*a+b*b
    v=b*(3*a*a-b*b)
    z=(1-d/4)*(d-1)*(d-1)-v*v/(d*d*d)
    chk("spindle",F('.09')<d.l,d.r<F('2.73'),z.l>F('.016')>F(1,64))
chk("triangle",F(1,192)-F(1,250)>F('5.75')*ga,14*F('3.5')*ga<F(2,250))
def cospoly(x,n):
    return sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(n))
def sinlo(x):return x-x**3/6
chk("angles",cospoly(F('.585'),4)>F(5,6)>cospoly(F('.586'),5),
    2*F('.585')>pihi/3,2*F('.586')-pilo/3<F('.126'))
for j in range(1,5):
    chk("gaps", 2*(4-j)*F('.15')+32*ga+j*F('.126')<pilo/3)
za=F('.002')
chk("four cycles", 16*ga<za, F('.15')/2-za==F('.073'),
    2*(1-za)*sinlo(F('.073'))/20-F(1,400)>2*za+za*za,
    sinlo(F('.026'))>F(1,40), 2*sinlo(F('.047')/2)>q(16),
    2*cospoly(F('.047')/2,3)<2-q(16))
chk("certificate",F(4*8192-1,2**26)/pihi>162*q(20),
    (F(3,4)-F(33,16)*q(20))**2>F(11,20),
    F(5,8)-F(4,5)*F(3,4)==F(1,40))
# Sections 8 and 9. The wrapping and rounding errors are charged once each.
chk("box", F(1,512)+F(1,1024)+F(1,128)==F(11,1024),
    1-F(11,1024)>F(253,256),
    F(253,256)-F(1,2048)-F(3,1024)==F(2017,2048)>F(63,64),
    4*q(24)==q(11)**2, 12*pihi<38,
    114*q(22)<29*q(20), 1-29*q(20)>F(253,256),
    2*38+22+25==123, F(8*4*(16+2),6)+24<256, 256*q(20)<F(1,4),
    2*120**2>160**2, 120+30==150, 151<162,
    2*u+38==2*estar+90, 2*(2*u+38)==16748045208)
neg("failure to pay for the boundary",1-F(11,1024)>F(127,128))
b=66+4*u;bound=41+4*b+68
chk("transfer",b==16748045198<2**34,bound==66992180901<2**36,216*u<907153079000)
neg("next tower",bound<2**35)
print("Checks",sum(counts.values()),"groups",len(counts),"negative controls",5)
print("Families",fam)
print("Exponents",hstar,estar,u,"upper bound for log2 Z",bound)
