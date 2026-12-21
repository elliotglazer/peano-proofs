"""Rational checks for the centred lists and the weighted interval argument."""
from fractions import Fraction as Q
from itertools import product, combinations
from hashlib import sha256
from pathlib import Path
import sys
import draft

here=Path(__file__).resolve().parent
def pin(p):
    return sha256(p.read_bytes().replace(b'\r\n',b'\n')).hexdigest()

def frozen():
    n=0
    for s in (here/'FROZEN-SHA256SUMS').read_text(encoding='utf8').splitlines():
        sha,name=s.split('  ',1)
        p=(here/name).resolve()
        if pin(p)!=sha: raise ArithmeticError('wrong frozen manifest')
        if p.name.startswith('BASE-'):continue
        for row in p.read_text(encoding='utf8').splitlines():
            key,file=row.split('  ',1)
            if pin(p.parent/file)!=key:raise ArithmeticError(file)
            n+=1
    print(n,'frozen files checked')
frozen()
sys.path.insert(0,str(here.parent))
sys.path.insert(0,str(here.parent/'moment'))
import revision
import check46
from check_rotations import check

m=2**21
h=21
k=6144
w=k*(65*k//64+1)
omega=Q(1,25000)
delta=Q(199,1000)
J=127*2**35

def congruence():
    ell=65*k//64
    d=k*(k+1)//2
    s=k*ell
    rho=Q(1,2**40)
    nu=Q(1,2**100)
    P=2*w-d+rho
    check(k%64==0 and w==38344704 and w==s+k,'order of moment')
    check(65**4095>64**4095*2**42*(d+1),'growth')
    check((2*k)**4096<2**61440 and 4*k*2**61440<2**65536,'depth')
    check(k*k*2**65536<2**65600,'list')
    check(d*2**67000<2**67100 and 2*w*14<2**100,'first violation')
    check(2+131200<2**100 and 2+2*s*14<2**100,'conditioning')
    check(s<2**28 and 2*ell*(1+28*k)+k*14+P<2**100,'factorials')
    check(nu<rho/4 and rho*(1-Q(1,ell))-nu>rho/2,'gain')
    check(2*(s-k+1)-nu>4*d and -nu+4*d>2*d+nu,'increase')
    for a,b in ((1,0),(0,1)):
        z=(d-k)*(a+b)+k*(k*b-a)+(2*k-d)*a+2*s*b-Q((2*k-d)*b+2*s*k*b,ell)-P*(1-Q(1,ell))*b
        check(z==-rho*(1-Q(1,ell))*b,'lift')
        bound=(2*k-d)*a+2*s*b-P*(a+ell*b)/(ell+1)
        check(bound==(d-rho)*(a+ell*b)/(ell+1)-d*a,'envelope')
    print('Degree',k,'ell',ell,'w',w,'and both normalized exponents checked.')
    check46.small_lifts()
    check(180*m-28>100000 and 2**67100+2*w+22*k<2**99980,'absolute terms')
    check(2*(80+4*m+200*k*m+2**67101)<2**99980,'fixed count')
    check(rho+Q(100*w+50*k,2**47)+Q(1,2**20)<Q(1,180),'inverse scale')
    check(Q(1,180)+Q(50,2**47)+Q(3,2**100)<Q(1,160),'shift density')
    check(6*k*51<2**22 and 100*2**13>60*k,'prime powers')
    check((384+2*27)*k*k<2**35 and 2*k*k<2**27 and 4*k<2**16,'exceptions')
    check(3*k*(Q(50,2**13)+Q(17,m))<2**25,'prime limit')

def centres():
    # Binary exponents and the rotation of each aligned block.
    jcount=0
    for j in range(1,11):
        M=2**j
        pos=[sum((2*((i>>l)&1)-1)*16*2**l for l in range(j)) for i in range(M)]
        check(pos==[32*i-16*(M-1)for i in range(M)],'centred valuations')
        for l in range(j):
            v=2**l
            for start in range(0,M,v):
                off=pos[start]+16*(v-1)
                check(abs(off)<=16*(M-v),'block')
                check(pos[start:start+v]==[off+32*i-16*(v-1) for i in range(v)],'translation')
                jcount+=1
    print(jcount,'centred block offsets checked')
    check(2**32<5**16<2**38,'denominators')
    check(38*2**14+4<2**20 and 20*m*(89+180*m)<2**500,'large list')
    check(38*2**14+20*(89*2**14+1)<2**26 and 20*2**14<2**19,'short list')
    check(3*(4*5**31*2**14+1)<2**91 and 2*91*4<244*3,'support')
    check(488*m//2**13+30+2*m.bit_length()<m,'determinants')
    check46.valuation()

def concentration():
    check(8*4*10**5*25000<2**80*m**4,'rounding')
    check(201**100<2*200**100 and Q(1,200*2**19)>omega/10**5,'norm gap')
    check(Q(3645,100)*Q(4,3)<50 and Q(3,100)*341>1,'two images')
    check(288000**200<2**3629,'exponential comparison')
    c=Q(363,10);v=Q(1,288000)
    check(Q(3629,100)<c*(1-v),'envelope at v')
    rate=c*(Q(999,1000)-v/omega)-Q(145,100)/(2**27*341*omega)
    check(Q(8,100)*341>27 and rate>33,'concentration')
    check(c*(Q(999,1000)-Q(1,125000)/omega)<33,'reject slack envelope')
    print('Moment tail coefficient exceeds',rate,'>33.')
    small=488+4*2**22+2*(200*2**14+50+2+4*2**14)+1+4
    check(small<2**26 and small+6*2**26<2**30,'small count')
    check(4*2**35<=256*2**29,'fixed small charge')
    check(3*(2**14*4*5**31*3+1)<2**100 and 38*2**14*3+1<2**22,'large support')
    check(2**(28+20-40)==2**8,'rho')
    high=Q(1458,10)*w+2**9+6*2**22+2**20
    root=2*(1+k*(38*2**14+4)+2**21)
    check(high<Q(524,100)*2**30 and root<Q(713,100)*2**30,'parent counts')
    tail=33*J*omega
    check(tail>Q(536,100)*2**30 and tail*Q(1333,1000)>Q(715,100)*2**30,'tail rates')
    check(Q(2,100)*2**30>2**24 and (Q(536,100)-Q(524,100)*Q(101,100))*2**30>2**24,'union margin')
    check(tail-2*(2**29+2**30+2**22*h)>2**30,'small margin')
    check(33*2**33*omega>2**23,'slope')
    check(2**11*k*k*2*4<2**64 and 256*2**24>64,'union')
    check(2*k*32*2**14*2>tail*Q(4,3),'uncentred charge does not fit')
    check(4*J*omega<high,'earlier binomial rate insufficient')
    print('Root count per 2^30 R',Q(root,2**30),'tail at least',tail*Q(1333,1000*2**30))
    print('Large parent count per 2^30 r',high*Q(101,100*2**30),'tail at least',tail/2**30)
    print('Rejected old binomial rate, uncentred grid and slack envelope.')

def weights():
    a=896;b=5248;n=2**28
    alpha=Q(66,100);u=Q(81,1000);t=Q(15,1000)
    check(n>=2*b*(b-1) and a+b==k,'second coefficient')
    def cost(p,w=alpha):
        return t*(u*u/w+u*u-max(0,u-1+p)**2+(w*p+1-p)/a)+((w*p)**2+(1-p)**2)/(b-1)
    crit=(t*(2*(1-u)+(alpha-1)/a)-Q(2,b-1))/(2*t-2*(alpha*alpha+1)/(b-1))
    check(crit==Q(6389820607,6923338240)and 1-u<=crit<=1,'stationary point')
    check(t>(1+alpha**2)/(b-1),'concavity')
    beta=Q(331,10**6)
    vals=[cost(p) for p in (Q(1,2),1-u,crit,Q(1))]
    check(max(vals)<beta and cost(crit,Q(1))>beta,'weighted cost and equal-weight control')
    L=n+2*a
    gain=Q(a*L,n*(a-1))*(2*t*u*n*delta/L-beta)-t*t/2
    check(gain>omega,'cancellation')
    bad=Q(a*L,n*(a-1))*(2*t*u*n*Q(197,1000)/L-beta)-t*t/2
    check(bad<omega,'old delta insufficient')
    print('Weighted interval maximum',max(vals),'<',beta)
    print('Second sum at least',gain,'>',omega)
    print('Rejected unit weights and the old value of delta for these constants.')

def small_windows():
    # Small examples verify the normalization, both multiplicities and
    # Jensen for a pair coefficient shared by intervals of different weights.
    count=0
    from collections import defaultdict
    for a in (2,3,4):
        n=6
        for states in product(range(3),repeat=n):
            pairs=defaultdict(list)
            A=B=diag=total=0
            z=[2*(i%2)-1 if i%3 else 1 for i in range(n)]
            for q in range(1-2*a,n+1):
                for parity in (0,1):
                    classes=[[h for h in range(max(0,q),min(q+2*a,n))if h%2==parity and states[h]==j]for j in (1,2)]
                    classes.sort(key=len,reverse=True)
                    for group,weight in zip(classes,(66,100)):
                        total+=sum(z[i]for i in group)
                        A+=weight*(sum(z[i]for i in group)**2-len(group))
                        B+=weight**2*len(group)**2
                        diag+=weight**2*len(group)
                        for i,j in combinations(group,2):
                            pairs[i,j].append(weight)
            check(total==2*a*sum(z[i]for i,v in enumerate(states)if v),'cover count')
            ss=mm=0
            for (i,j),ws in pairs.items():
                gap=(j-i)//2
                check(len(ws)==2*a-2*gap,'pair overlap')
                w=Q(a-gap,a);lam=Q(sum(ws),len(ws))
                ss+=w*lam*z[i]*z[j]
                mm+=w*lam**2
            check(4*a*ss==A and 4*a*mm<=B-diag,'window coefficient')
            count+=1
    print(count,'weighted window tests passed.')

def labels():
    tau=Q(1999,10000)
    kap=1-5*tau
    check(kap==Q(1,2000),'slope threshold')
    check(1/kap**2+1/kap<=4002000 and 1/kap**2+1/(kap*tau)<=4020000,'Lipschitz constants')
    check(7*4002000<=28100000 and 28100000+4020000==32120000,'products')
    check((72000000-7)**2>5*32120000**2 and 16**2>Q(5003,1000)*38,'norm cost')
    err=(300*Q(1,2**39)+1024*Q(1,2**64))*38
    check(1/tau+err<Q(5003,1000) and err<Q(9,10000),'norm')
    drift=Q(38,2**54)+72000000*16*(Q(1,2**47)+Q(1,2**320))
    check(drift<Q(1,10000),'drift')
    check(delta+Q(1,2**13)<Q(1992,10000),'arc')
    slack=Q(999,1000)-Q(5003,1000)*Q(1992,10000)
    check(slack>Q(2,1000) and Q(2,1000*49*38)>Q(1,2**20),'final collision')
    print('Drift less than',drift,'slack',slack)
    y=J+1400*m+4
    check(3*259025+1184<m and y==4366622785540 and y<2**42 and 2*y+2<2**43,'order')
    print('J',J,'m',m,'h',h,'inner exponent',y,'<',2**42)

def check_source():
    s=draft.build()
    check(s==(here/'upper.tex').read_text(encoding='utf8'),'assembled text')
    print('Article',sha256(s.encode()).hexdigest())
    revision.validate(s)
    check(s.count(r'\begin{document}')==s.count(r'\end{document}')==1,'document')
    check(s.count('2^{2^{2^{42}}}')==5 and s.count('2^{2^{2^{43}}}')==1,'thresholds')
    for tok in ('1972/10000','5.051','197/1000','6.12r','0.335','153366528','12288','1962/10000','-27}R','83/10^6','2^{46}','2^{47}'):
        check(tok not in s,'stale '+tok)
    old=(here.parent/'moment/final.tex').read_text(encoding='utf8')
    for a,b in [('A second average over rotations','Agreement on the rotated grids'),('The finite graph','A Cartesian square specified without a rotation list')]:
        check(old.split(a)[1].split(b)[0]==s.split(a)[1].split(b)[0],a)

if __name__=='__main__':
    print('Python',sys.version.split()[0])
    check_source()
    congruence()
    centres()
    concentration()
    weights()
    small_windows()
    labels()
    print('PASS')
