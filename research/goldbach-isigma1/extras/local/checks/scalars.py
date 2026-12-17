"""Rational checks for TG-L02 through TG-L08. No third-party packages.
Run python3 -I -B scalars.py from this directory.
"""
from fractions import Fraction as Q
from math import factorial


def check(valid, label):
    if not valid:
        raise ArithmeticError(label)
    print("pass", label)


def series(x, m):
    return sum(x**j / factorial(j) for j in range(m+1))


e0, e1 = Q('2.71828'), Q('2.71829')
p0, p1 = Q('3.14159'), Q('3.14160')
c1, c2 = Q('1.2'), Q('1.5')
g1, g2 = Q('3.55'), Q('2.7')
l2 = Q('.7')
check(g1*c1*l2 == Q('2.982') and g2*c2*l2 == Q('2.835'),
      "height by conductor")
check(Q('4.2')-Q(1,6)-Q(2,3)<Q('3.5') and
      4 - Q(10,19) < Q('3.5'), "real slope constants")
check(c1**2/(38**3) < Q('.01')**2 and
      Q('1.5')/(Q('.49')*Q('.99')) < Q('1.6')*Q('1.99')
      and 2*(1-3*Q('.01')**2) > Q('1.99')
      and Q('1.5')*(1+Q('2.25')/400)<2*Q('1.6'),
      "derivative at zero")
check(Q(1,2)+Q('1.6')==Q('2.1') and
      9+Q('1.6')*Q('3.5')<15 and
      e0**2 > g1 and Q('2.6')*Q('.6')+1<Q('3.5'),
      "zero residue")
check(e0**10>37 and 3/Q('.65')**2<8, "low gamma and Poisson")
check((Q(26,24**2)+Q(9,8))*c1**2 < Q(7,4) and
      l2**3/24 < Q(1,60) and
      Q(7,4)*(1+2*Q(1,60))<2, "reflection loss")
check(Q('.62')*(1+2*l2**3/24)<Q('.64') and
      4*l2**3/3 < Q('.5') and g1**3 < e0**4 and
      Q(4,3)+Q('3.5')<Q(31,6), "loss absorbed in both rows")
check(e1*(Q(6,100)+Q(36,25)) < 5 and
      2*Q('.65') > 1+Q('1.5')**2/400, "high gamma rotation")
check(10*(c1*31)**3 < Q('.62')*g2**13*series(Q('.95'),2) and
      10*(c2*24)**3 < Q('.62')*g2**18, "high zeros unrestricted")
check(Q(8,9)**6 < Q(1,2) and Q(3,4)**3 < Q(1,2),
      "geometric tails")
check(Q(1,2)-Q(2,32)-Q(1,64)>Q(1,4) and
      Q(16)**2*2<64**2, "dominant coefficient margin")
check(Q(8,9)**5 > Q(1,2), "negative control, five tail steps insufficient")
delta, y = Q(1,4), 2
w = delta**2/(1+y*y)
ratio = (1+y*y)*(1+y*y-delta**2)/((1+y*y+delta**2)**2-4*delta**2)
check(1-3*w < ratio < 1, "negative control, no unweighted dominance")

lam = Q('.65')
check(2*(Q('1.57')-Q('.6'))*(Q('1.57')+Q('.576'))>4 and
      Q('3.14')*(1-Q('.571')**2/2)*(Q('.5')-Q('.571')**2/24)>Q('1.25'),
      "paired gamma at small arguments")
check(Q(5,24)*series(Q('1.66'),4)>1 and
      Q(5,4)*(p0-2)*Q(7,6)>Q('1.66') and
      1+Q(4,5)*(Q(2,3)+Q(2,81))>Q('1.55') and
      5*(p0-2)/8>l2, "paired gamma envelope")
h2 = p1/(4*lam**2)*(lam**2+Q(1,9))**2/(1+Q(4,9))
h3 = p1/(2*lam**2)*(lam**2+Q(1,9))**2/series(Q(31,60),6)**2
h4 = p1/(8*lam**2)*max(lam**2,Q('3.52')/series(Q('1.75'),6))**2
check(max(h2,h3,h4)<Q('.62')**2 and Q('1.55')*lam>1 and
      Q('.75')**2<1-lam**2<Q('.76')**2, "paired gamma endpoints")

p_list = [11,13,17,19,23,29,31,37,41,43]
s = sum(Q(1,(p-1)**2) for p in p_list)
base = Q(3,4)*Q(15,16)*Q(35,36)
check(312//43 >= 7 and base+Q(1,4*16*36)<Q('.685')
      and s<Q('.031') and
      2*(base-Q('.685')*Q('.031')-Q(1,88))>Q('1.30'),
      "optional odd cutoff")
check(Q('.25')*Q('1.18')<Q('.55')**2 and
      Q('.321')*Q('.55')+Q('.0016')+Q('.4')<Q('.59') and
      130*Q('.00189')<Q('.25') and
      130**3*25**2*Q('.011')**4 > 2**4 and
      Q('.321')*Q('1.79')+Q('.0016')+Q('.011')<Q('.59'),
      "optional split")
def margin(minor):
    return Q('2.60')/e1**2-Q('.0012')-Q(minor)*Q('.507')-Q('2.5')*Q('.042')**3*Q('4.2')-Q('.0043')

check(margin('.59')>Q('.046') and Q('.046')*e0**2>Q('.694')**3,
      "optional coefficient four")
check(margin('.60')*e0**2<Q('.694')**3,
      "negative control, unchanged minor bound insufficient")
check(6*Q('.0305')*e0**2/4>Q('.694')**3,
      "article coefficient six")
