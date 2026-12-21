"""Triangle-richness consequences, integer and rational arithmetic."""
from fractions import Fraction as Q

def check(ok):
 if not ok:raise ArithmeticError('arithmetic check')
def atan(x,n):
 return sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))

w=Q(143,145); u=Q(24,145)
rho=Q(173205080756887,10**14);R=rho+Q(1,10**14)
pl=16*atan(Q(1,5),12)-4*atan(Q(1,239),11)
pu=16*atan(Q(1,5),13)-4*atan(Q(1,239),10)
tl=2*atan(Q(1,12),10);tu=2*atan(Q(1,12),11)
check(rho**2<3<R**2 and 3<pl<pu<4 and 0<tl<tu<1)
check(w*w+u*u==1 and u/(1+w)==Q(1,12))
I=Q(7,4)*w*u+(Q(1,4)-2*w*w)*tl+(2*w*w+Q(1,2))*pu/6-rho*(Q(5,4)*w*w-Q(3,2)*w+1)
Bl=(tl-w*u-R*(1-w)**2)/2
Bu=(tu-w*u-rho*(1-w)**2)/2
J=Q(195079346632099,524288000000000000)
p=4*(I-Bl/2)/(pl*w*w)
q=2*(Bu-J)/(pl*w*w)
P=Q(10270160276,10**12); H=Q(646215484,10**12)
check(0<p<P and 0<q<H and 486*P<5)
print('p_A+p_B <',P)
print('(p_B-p_Q)/2 <',H)
for m,goal in zip(range(459,465),(443,427,411,395,380,364)):
 check(m*P+(goal-1)*H <5 <=m*P+goal*H)
 print('unit pairs',m,'triangular pairs >=',goal,'triangles >=',(goal+2)//3)
check(464*P+364*H>5)
print('Rejected raising 364 to 365 by the rounded inequalities.')
print('PASS')
