#include <math.h>
#include <stdio.h>
#define N 2501
double f(double t){return !t?1:sin(t)/t;}
int main(void){
  double v[N],w[N],u[N];
  for(int i=0;i<N;i++){v[i]=1+5*f(i/100.);w[i]=5*f(i*sqrt(.375)/100.)-.5;}
  for(int ir=25;ir<=66;ir++){
    double r=ir/100.,s=sqrt(1+2*sqrt(2./3)*r+r*r), max_gap=-1,ba=0,bb=0;
    for(int i=0;i<N;i++)u[i]=1.25*(f(i*r/100.)+3*f(i*s/100.))-.5;
    for(int ia=0;ia<100;ia++)for(int ib=0;ib<150;ib++){
      double a=ia/100.,b=ib/100.,gap=1;
      for(int i=0;i<N;i++){double m=(v[i]+a*w[i]+b*u[i])/6/(1+1.5*(a+b));if(m<gap)gap=m;if(gap<=max_gap)break;}
      if(gap>max_gap){ba=a;bb=b;max_gap=gap;}
    }
    if(max_gap>-.0005)printf("a=%g b=%g r=%.3g s=%.5g gap=%.8g\n",ba,bb,r,s,max_gap);
  }
}
