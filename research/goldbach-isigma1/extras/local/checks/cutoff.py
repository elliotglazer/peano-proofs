"""Exact diagnostics for TG-L07, joined §7, and TG-L19. No packages.
Reproduce by running python3 -I -B cutoff.py from this directory.
"""
from fractions import Fraction as Q
from math import factorial


def check(title, good):
    if not good:
        raise ArithmeticError(title)
    print("pass", title)


emin, emax, pi0 = Q('2.71828'), Q('2.71829'), Q('3.14159')
lmax = Q('.694')
Tmin = 2**37
B = Q('26.5')
x = Q('.65')
low = Q('1.18')
log2lower = sum(Q(2, (2*k+1)*3**(2*k+1)) for k in range(3))
check("log range", log2lower > Q('.693') and
      log2lower+Q(2,7*3**7)*Q(9,8) < lmax and
      36*log2lower > Q('24.9') and 37*log2lower > 25)
check("radius cutoff and stricter paired strip",
      Q('2.7')**2/2 == Q(729,200) and
      Q('2.7')*Q('1.3')*Q('.7') == Q('2.457') and
      Q('2.457')+Q('.043') == Q('2.5') and
      Q(9,40)-Q(1,5) == Q(1,40) and
      Q(9,40*38) < Q('.01') and 38 > 5**2)
check("paired local residue loss",
      (Q(26,24**2)+Q(9,8))*Q('.7')**2*Q(9,40)**2 < Q('.03') and
      Q('.62')/Q('.97') < Q('.64'))
check("paired high rotation at lower endpoint",
      10*Q('31.2')**3 < Q('.62')*Q('2.7')**13*Q('1.22'))
# Bound e^x from above by the series and geometric bound on the remaining terms.
def exp_upper(x, k):
    if not 0 <= x < k+2:
        raise ArithmeticError("tail range")
    return (sum(x**j/factorial(j) for j in range(k+1))+
            x**(k+1)/factorial(k+1)/(1-x/(k+2)))


def high_cost(c):
    return 10*(24*c)**3/exp_upper((c-Q('.75'))*24,60)


check("negative control, cutoff 1.29 would be insufficient", high_cost(Q('1.29')) > Q('.62'))
check("logarithmic thresholds",
      (37*lmax)**8 < low**2*Tmin and low < 25**2*Q('.00189') and
      low < 25**3*Q('.000076') and 350000**2<Tmin)
check("rational lattice and conductor",
      Q('6.284') > 2*Q('3.14160') and
      4*Q('6.284')**2 < 3*Q('2.7')**4 and Q('2.7')**2 < 8)
check("normalization",
      Q('.32')+Q('3.5')*Q('2.7')/350000+Q('2.2')*Q('.000076') < Q('.3202') and
      Q('20.48')*Q('.000076') < Q('.0016'))
check("wave and energy",
      Q('1.075')*emax<pi0 and
      Q('2.6') < 16*(x*x-Q('.25')) and
      2+Q('3.6')/24+Q(23,24**2)<Q('2.2') and
      Q('20.48')/2**18+Q('6')*Q('.00378')/350000 < Q('.001') and
      1/emin**2 < Q('.14') and Q('1.001')*(Q('.5')+Q('.14')/25)<Q('.507'))
check("minor split at three tenths",
      150*Q('.00189') < Q('.3') and 150**3*25**2>200**4 and
      Q('.3')*low<Q('.60')**2 and Q('2.7')*low<Q('1.79')**2 and
      Q('.321')*Q('.60')+Q('.0016')+Q('.4') < Q('.60') and
      Q('.321')*Q('1.79')+Q('.0016')+Q('.01') < Q('.60'))
check("major replacement",
      Q('1.02')+4*Q('3.14160')*Q('1.005')*Q('2.02')/5 < 7 and
      7*(low/25)**2 < Q('.125')**2 and
      Q('.321')*Q('.125')+Q('.0016')+2*Q('.000076') < Q('.042') and
      4*Q('1.005')*Q('1.02')<Q('4.2'))
overhead = Q('2.5')*Q('.042')**3*Q('4.2')
base = Q('2.52')/emax**2-Q('.0012')
check("sensitive weighted bounds",
      Q('.60')*Q('.507')+overhead < Q('.305') and
      Q('1.02')/864+64*Q('1.02')*Q('.000076')**2 < Q('.0012') and
      base > Q('.3398') and
      3*Q('.507')*Q('1.415')*(1+Q('.7')/25)*Q('.00189')<Q('.0043') and
      Q('.3398')-Q('.305')-Q('.0043') == Q('.0305') and
      6*Q('.0305')*emin**2>4*lmax**3)
check("negative control, energy coefficient .601 loses .305 budget",
      Q('.601')*Q('.507')+overhead >= Q('.305'))
signed = Q(3,4)*Q(15,16)*Q(35,36)
shorter = 1-Q(1,4)-Q(1,16)-Q(1,36)+Q(1,4*16)+Q(1,4*36)+Q(1,16*36)
check("odd sum and missing triple at 104",
      signed-Q(1,10**2)-Q(1,12**2)-Q(1,16**2)-Q(1,32)>Q('.63')
      and 3*5*7==105 and shorter-signed==Q(1,4*16*36))
check("parity shift",
      Q('2.12')-Q(10,23)<Q('1.69') and
      Q('1.15')*emax**2<2*pi0*(1+Q('.31')+Q('.31')**2/2+Q('.31')**3/6) and
      Q('.665')*emax**2 < 2*pi0*Q('.88') and Q('.65')+Q('1.5')/100==Q('.665'))
check("negative control, one parity with original digamma envelope",
      Q('1.075')*emin**2 > 2*pi0)
check("new endpoint",
      B**4 < Q('.9')*emin**13*Q('1.25') and
      Q('2.7')*low < Q('1.785')**2 and
      Q('2.7')*Q('.9')<Q('1.56')**2 and
      2*low<Q('1.54')**2 and 2*Q('.9')<Q('1.35')**2 and
      Q('.08')*low<Q('.31')**2)
for c,p in [(42,'.025'),(1000,'.0023')]:
    check("principal allowance "+p,
          c*Q('.00189')<({42:Q('.08'),1000:2}[c]) and c**3*25**2*Q(p)**4 > 2**4)


def minor(P, principal, improve=False):
    coeff = (Q('.3202')-Q('.64')*Q('1.12')/B if improve else Q('.321'))
    return coeff*Q(P)+Q('.0016')+Q(principal)


check("wide and narrow minor cases",
      minor('.31','.4') < Q('.505') and minor('1.54','.025') < Q('.528') and
      minor('1.35','.025') < Q('.505') and
      minor('1.785','.0023',True) < Q('.528') and minor('1.56','.0023') < Q('.505'))
check("proper powers and logarithmic correction",
      Q(1,3)+Q(4,2**19)<Q('.34') and Q('.34')*Q('.0043')<Q('.0015') and
      emax/Q('.91')<3 and Q('1.09')>(B+Q('.7'))*Q('.04'))


def prime_weight(bound):
    return Q('2.60')/emax**2-Q('.0012')-Q('.507')*Q(bound)-overhead-Q('.0015')


check("coefficient two, lower range",
      prime_weight('.528')>Q('.0806') and Q('.0806')*emin**2 > 2*(Q('.96')*lmax)**3)
check("coefficient two, higher range",
      prime_weight('.505')>Q('.092') and Q('.092')*emin**2 > 2*lmax**3)
check("negative controls, no log saving or no parity gain",
      prime_weight('.528')*emin**2 < 2*lmax**3 and
      prime_weight(minor('1.785','.0023'))*emin**2 < 2*(Q('.96')*lmax)**3)

