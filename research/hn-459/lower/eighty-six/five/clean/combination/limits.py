"""Exact scalar inequalities after the geometric and angular checks. Standard library."""
from fractions import Fraction as Q
from math import comb, factorial
def need(x,key):
 if not x:raise ArithmeticError(key)
def atan(q,n):
 x=Q(1,q)
 return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n))
def main():
 pi0=Q(31415926535,10**10)
 pl=16*atan(5,12)-4*atan(239,11)
 ph=16*atan(5,13)-4*atan(239,10)
 need(pi0<pl<ph<pi0+Q(1,10**10),'Machin bounds')
 need(factorial(16)>10**9 and Q(11,10**10)<Q(1,14500000),'angle padding')
 w=Q(143,145);u=Q(24,145)
 tl=2*atan(12,10); th=2*atan(12,11)
 rl=Q(173205080756887,10**14)
 rh=rl+Q(1,10**14)
 need(rl**2<3<rh**2 and w*w+u*u==1 and u/(w+1)==Q(1,12),'geometry')
 Il=(tl-w*u-rh*(1-w)**2)/2
 Ih=(th-w*u-rl*(1-w)**2)/2
 I=Q(7,4)*w*u+(Q(1,4)-2*w*w)*tl+(2*w*w+Q(1,2))*ph/6-rl*(Q(5,4)*w*w-Q(3,2)*w+1)
 B=Q(135935,10**8); p=Q(10270161,10**9); ps=Q(1779531,10**9)
 need(0<Il<Ih<B and 4*B/(pl*w*w)<ps and 4*(I-Il/2)/(pl*w*w)<p,'base integrals')
 need(w/2-rh*u/2-(1-w)/2>Q(1,3) and Q(1,2)+2*(1-w)<1,'inside')
 need(Q(38390315,2*10**8)+Q(345,1000)<Q(537,1000),'large degrees')
 score=465*p+ps*Q(250786,2000)
 need(score==Q(4998765595683,10**12)<5,'score')
 print('p, p*, mean',p,ps,score)
 beta=Q(-1757,500); eta=Q(-346,10000); gamma=Q(1197,10**5); tau=Q(9893,10000)
 R=(Q(9326,840000),Q(9160,840000)); u=(Q(64690,10000),Q(159215,10000))
 U=(Q(1217,830000),Q(6529,420000),Q(100,830000),Q(332,420000))
 B=[tau*j*(84 if k%2==0 else Q(85,2)) for k,j in enumerate(U)]
 H=sum(j*Q(1,4)*2 for j in R)+sum(j*a/10000 for j,a in zip(U,(2500,2500,7500,2500)))
 print('H(1,0)',H)
 need(H==Q(20643,1328000),'H')
 def D(n):return eta+2*H+(n-2)*gamma+2*sum(r*(n*z-85*tau)for r,z in zip(R,u))-sum(B)
 need(D(85)==Q(3804238486867,99600000000),'85')
 def caps(n,m):
  return (n*(n-1)-Q(4,9)*(37*m-155*(n-2)),n*(n-1)-Q(2,9)*(73*m-305*(n-2)))
 for n in (83,84,85):
  jr,cf=caps(n,466)
  low=beta*comb(n,2)+466*D(n)
  print('order',n,'journal',jr,'conference',cf,'D(n)',D(n),'lower',low,'far',20*466-55*n+12*(n-6))
  if n==83:need(max(jr,cf)<22*466-66*n==4774,'low order')
  else:need(D(n)>0 and max(jr,cf)<=5206<low and 20*466-55*n+12*(n-6)>5206,'high order')
 need(466*p+ps*Q(250786,2000)>5,'control: same prices at 466')
 need(beta*comb(85,2)+465*D(85)<caps(85,465)[1],'control: conference at 465')
 print('PASS')
if __name__=='__main__':main()
