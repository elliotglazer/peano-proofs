#include <math.h>
#include <stdio.h>
double f(double t){return !t?1:2*j1(t)/t;}
int main(void){
   double a=1./6,b=2./3,r=23./24,mm=1;
   for(int i=0;i<1000000;i++){
     double t=i/10000.,z=f(t)+a*f(sqrt(.4)*t)-b*f(r*t);
     if(z<mm)mm=z;
     if(i%10000==9999){if(mm<-.003)printf("t in [%d,%d]: min=%.7g\n",i/10000,i/10000+1,mm);mm=1;}
   }
}
