#include <math.h>
#include <stdio.h>
double f(double t){return !t?1:2*j1(t)/t;}
int main(void){
double v[4001],w[4001],u[4001];
for(int i=0;i<=4000;i++){v[i]=f(i/100.);w[i]=f(i*sqrt(.4)/100.);}
for(int ir=15;ir<=64;ir++){
  double r=1-1./ir,max_gap=-1,ba=0,bb=0,mm=0;
  for(int i=0;i<=4000;i++)u[i]=f(i*r/100.);
  for(int ia=10;ia<60;ia++)for(int ib=70;ib<182;ib++){
    double a=ia/200.,b=ib/200.,gap=1,z=0;
    for(int i=0;i<=4000;i++){double m=v[i]+a*w[i]-b*u[i];if(m<z)z=m;gap=(1-.8*a-b+8*z)/9/(1+2*a);if(gap<=max_gap)break;}
    if(gap>max_gap){ba=a;bb=b;max_gap=gap;mm=z;}
  }
  if(max_gap>0)printf("a=%g b=%g r=1-1/%d m=%.8g cap=%.7g gap=%.7g\n",ba,bb,ir,mm,(1-.8*ba-bb)/8,max_gap);
}}
