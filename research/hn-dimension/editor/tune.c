#include <stdio.h>
#include <math.h>
static double f(double x){return x==0?1:2*j1(x)/x;}
int main(void){
 double F[1301],R[1301],S[1301];
 for(int i=0;i<=1300;i++){F[i]=f(0.01*i);R[i]=f(sqrt(.4)*.01*i);}
 for(int q=2;q<=32;q++){
  double r=1-1./q;
  for(int i=0;i<=1300;i++)S[i]=f(r*.01*i);
  double cmin=1, ymax=-1, cb=0,wb=0;
  for(int j=0;j<=800;j++){
   double c=j*.001;
   double m=-1;
   for(int h=0;h<=400;h++){
    double w=h*.001;
    double z=1;
    for(int i=400;i<=1300;i++){double v=F[i]+w*R[i]-c*S[i]+(.125-.1*w-.125*c);if(v<z)z=v;if(z<m)break;}
    if(z>m)m=z;
    if(z>ymax){ymax=z;cb=c;wb=w;}
   }
   if(m>0&&c<cmin){cmin=c;printf("q=%d first c=%.4g gap=%.4g\n",q,c,m);}
  }
  printf("q=%d max c=%.4g w=%.4g gap=%.6g\n",q,cb,wb,ymax);
 }
}
