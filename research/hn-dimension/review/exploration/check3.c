#include <math.h>
#include <stdio.h>
double f(double t){return !t?1:sin(t)/t;}
int main(void) {
 double m=0;
 for(int i=0;i<300000;i++){
  double x=i/10000.,y=f(x)+.4*f(sqrt(.375)*x)+.175*(f(sqrt(27./128)*x)+3*f(sqrt(251./128)*x));
  if(y<m)m=y;if(i%10000==9999){if(m<-.074)printf("%d %.8g\n",i/10000,m);m=0;}
 }
}
