
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std;
struct Mat{
 int n;
 vector<double> v;
 Mat(int n=0):n(n),v(n*n,0){}
 double* operator[](int i){return v.data()+i*n;}
 void rowelim(int j,int k,double a){for(int i=0;i<n;i++)(*this)[j][i]+=a*(*this)[k][i];}
 void scale(int j,double a){for(int i=0;i<n;i++)(*this)[j][i]*=a;}
 double dot(int j,int k){double a=0;for(int i=0;i<n;i++)a+=(*this)[j][i]*(*this)[k][i];return a;}
 vector<double> orthog(){vector<double> v(n);for(int i=0;i<n;i++){for(int k=0;k<i;k++)rowelim(i,k,-dot(i,k)); v[i]=.5*log(dot(i,i)); scale(i,exp(-v[i]));}return v;}
 Mat mult(Mat &b){Mat m(n);for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++)m[i][j]+=(*this)[i][k]*b[k][j];return m;}
 void covplus(vector<double>w,Mat &A,double t){for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<n;k++)(*this)[i][j]+=t*A[k][i]*A[k][j]*w[k];}
};
double binom(int n,int k){double a=1;for(int i=0;i<k;i++)a=a*(n-i)/(1+i);return a;}
double s=.25*log(4./3);
int main(int ac,char**av){
 int n=atoi(av[1]),m=n+1,N=ac==3?atoi(av[2]):700;
 Mat F[3]={Mat(m),Mat(m),Mat(m)};
 // dual divided monomial flags at length equilateral. Frame changes by ±π/3 in normalized unitary symmetric tensor basis. Recurrence on rotated polynomial.
 for(int b=0;b<3;b++){
 double c=cos(b*M_PI/3),d=sin(b*M_PI/3);
 for(int i=0;i<=n;i++){
  auto p=F[b][i];p[0]=1;
  for(int l=0;l<n;l++){double u=l<i?-d:c,v=l<i?c:d;for(int k=l+1;k>=0;k--)p[k]=u*p[k]+(k?v*p[k-1]:0);}
  for(int j=0;j<=n;j++)p[j]*=sqrt(binom(n,i)/binom(n,j));
 }
 F[b].orthog();
 }
 vector<double>w(m),g(m);for(int i=0;i<=n;i++)w[i]=(n/2.-i)*exp(-s)+.1*(n/2.-i)*(n/2.-i)/n-.1*(n+2)/12.;
 double J=n*(n+1.)*(n+2.)/6;
 for(int it=0;it<N;it++){
  Mat H(m);for(int i=0;i<=n;i++)H[i][i]=1;
  double dt=.5/n,cost=0,pay=0,ent=0;
  for(int i=0;i<=n;i++)g[i]=(n-2*i)*s+.5*log(binom(n,i));
  for(int b=0;b<3;b++){H.covplus(w,F[b],-dt/3);}
  double e=0;
  for(int i=0;i<=n;i++)for(int j=0;j<=n;j++)e+=pow(H[i][j]-(i==j),2);
  for(int b=0;b<3;b++){F[b]=F[b].mult(H);auto z=F[b].orthog();for(int i=0;i<=n;i++)g[i]+=z[i]/3;}
  // save cumulative log
  static vector<double>cg(m);
  double gm=0;
  for(int i=0;i<=n;i++){double a=(n-2*i)*s+.5*log(binom(n,i)); cg[i]+=g[i]-a;g[i]=a+cg[i];gm+=g[i]/m;}
  for(int i=0;i<=n;i++){g[i]-=gm;cost+=w[i]*g[i];}
  vector<double>D=g;

  vector<pair<double,pair<int,int>>> crosses;
  vector<int> W(m),inverse(m);
  vector<double>A(m),B(m),L(m);
  for(int i=0;i<=n;i++){W[i]=inverse[i]=i;if(i){A[i]=-i*(m-i)/3.; B[i]=B[i-1]+w[i-1];}}
  for(int i=0;i<=n;i++)for(int j=i+1;j<=n;j++){
    crosses.push_back({(j-i)/max(1e-10,w[i]-w[j]),{i,j}});
    ent+=w[i]-w[j];
  }
  sort(crosses.begin(),crosses.end());
  auto push=[&](int r,double y){
   double a=A[r],b=B[r],x=L[r]; L[r]=y;
   if(b>0)x=max(x,-a/b);if(b<0)y=min(y,-a/b);
   if(y<=x || a+b*(x+y)/2<=0)return;
   double T=log(y/x);
   pay+=a*(1/x-1/y)+b*T;
   for(int j=0;j<r;j++)D[W[j]]-=T;
  };
  for(auto cc:crosses){
   int i=cc.second.first,j=cc.second.second;
   int a=inverse[i],b=inverse[j];
   for(int r=a+1;r<=b;r++){push(r,cc.first);A[r]+=j-i;B[r]+=w[j]-w[i];}
   for(int r=b+1;r<=a;r++){push(r,cc.first);A[r]-=j-i;B[r]-=w[j]-w[i];}
   swap(W[a],W[b]);swap(inverse[i],inverse[j]);
  }
  for(int i=1;i<=n;i++)push(i,1e14);
  double dd=0;for(auto a:D)dd+=a/m;for(auto &a:D)a-=dd;
  pay+=J*2*sqrt(2.)/3;
  double d=0;for(int i=0;i<=n;i++)d+=D[i]*D[i];
  if(it==0||it==N-1||it%200==199)printf("n=%d it=%d val=%.9f goal=.94280904 E=%.9f phi=%.9f d=%.6f e=%.6f\n",n,it,(pay-cost)/J,ent/J,cost/J,sqrt(d),sqrt(e));
  if(it==N-1){for(int i=0;i<=n;i++)printf("%.5f ",w[i]/n);puts("");
for(double u=.5;u<2.;u+=.05){
 vector<double>z;for(int i=0;i<=n;i++)z.push_back(i+u*w[i]);
 sort(z.begin(),z.end());double f=0;
 printf("%.2f ",u);
 for(int i=0;i<n;i++){f+=3*z[i]-n-i;putchar(f>0?'*':'.');}printf(" delta=%.3f\n",(z[n]-n*2./3)/n);
}
}
  double t=.2/(1+log(m));
  
  for(int i=0;i<=n;i++)w[i]-=t*D[i];for(int k=0;k<20;k++)for(int i=0;i<n;i++)if(w[i]<w[i+1]+1e-7){double a=.5*(w[i]+w[i+1]);w[i]=a+1e-7;w[i+1]=a-1e-7;}double Q=ent/J/.94;for(auto &x:w)x/=Q;
 }
}

