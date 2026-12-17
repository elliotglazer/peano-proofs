// Exploratory real relaxation. One row, first layer and Kummer coefficients.
// Not a proof and not a lower bound for the actual filtered comparison.
#include <algorithm>
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
using Real = double;
using Complex = complex<Real>;
const Real pi=acos(-1.0);
struct Choice {int m; vector<int> hits;};
struct Kummer {
  int k, samples, n;
  vector<int> units;
  vector<vector<Choice>> choices;
  vector<vector<Complex>> roots;
  Kummer(int k_,int samples_):k(k_),samples(samples_){
    for(int c=1;c<=k;c++) if(gcd(c,k)==1) units.push_back(c);
    n=units.size(); roots.resize(n); choices.resize(n);
    for(int a=0;a<n;a++){
      int c=units[a];
      for(int j=0;j<k;j++) roots[a].push_back(polar(1.0,2*pi*j*c/k));
      for(int m=1;m<=k;m++){
        const int b=gcd(abs(m-c),k);
        for(int i=0;i<k/b;i++){
          Choice ch{m,{}};for(int j=i;j<k;j+=k/b) ch.hits.push_back(j);
          choices[a].push_back(ch);
        }
      }
    }
  }
  Real cost(int c,const vector<Real>&w, Real l, Real s)const{
    const Real a0=2*l+s;
    auto f=[&](Complex z)->Real {
      Real rr=norm(z); if(rr>=1)return 1e9;
      Real sum=2*l*log(1+rr)-a0*log(1-rr);
      for(int j=0;j<k;j++)if(w[j])sum+=w[j]*log(2*norm(z-roots[c][j]))/k;
      return .5*sum;
    };
    Complex z(0,0);Real v=f(z);
    for(int t=0;t<40;t++){
      Real rr=norm(z);
      Complex g=(2*l/(1+rr)+a0/(1-rr))*z;
      for(int j=0;j<k;j++)if(w[j])g+=(w[j]/k)*(z-roots[c][j])/norm(z-roots[c][j]);
      if(abs(g)<1e-8)break;
      Real step=(1-rr)*(1-rr)/a0;
      for(int d=0;d<16;d++){
        auto z1=z-step*g;auto v1=f(z1);
        if(v1<v){z=z1;v=v1;break;}
        step*=.5;
      }
    }
    return v;
  }
  Real score(const vector<Real> &w, int print=0)const{
    Real l=w[k],s=0;
    for(int j=0;j<k;j++)s+=w[j]/k;
    if(s<1e-4)return -1;
    for(int j=0;j<k;j++)if(w[j]/k>s/2+l-1e-10)return -1;
    Real charge=0;
    for(int c=0;c<n;c++)charge+=cost(c,w,l,s)/n;
    Real gain=0, dl=log(512.0*k*k)/samples;vector<Real> y(k);
    for(int a=0;a<samples;a++){
      Real u=exp(dl*(a+.5))/(4*k);
      for(int j=0;j<k;j++)y[j]=min(u*w[j],1.0)/k;
      for(int c=0;c<n;c++){
        Real g=0;
        for(auto &ch:choices[c]){
          Real h=Real(ch.m)/k;
          Real v=-abs(h-l*u-round(h-l*u))-.5*u*s;
          if(v+s*u<=g)continue;
          for(int j:ch.hits)v+=y[j];
          g=max(g,v);
        }
        gain+=dl*g/u/n;
      }
    }
    if(print){
      printf("K=%d gap=%+.9f gain=%.9f charge=%.9f l=%.5g W=",k,(gain-charge)/s,gain/s,charge/s,l/s);
      for(int j=0;j<k;j++)printf("%.4g,",w[j]/s);
      puts("");fflush(stdout);
    }
    return (gain-charge)/s;
  }
};
int main(int argc,char**argv){
 int m=argc>1?atoi(argv[1]):10, rounds=argc>2?atoi(argv[2]):300;
 mt19937 rand(491517);normal_distribution<Real> real(0.,1.);
 for(int k=1;k<=m;k++){
   Kummer km(k,120);vector<Real> top(k+1,1.0);top[k]=.6;
   Real best=km.score(top);
   for(int rep=0;rep<14;rep++){
     vector<Real> cur(k+1);
     for(int j=0;j<k;j++)cur[j]=rep<4?1.:(rand()%3==0?0:exp(real(rand)*.65));
     cur[k]=exp(real(rand)-.7);
     Real val=km.score(cur);
     for(int i=0;i<rounds;i++){
       vector<Real>w=cur;Real step=exp(-4.*i/rounds);
       if(i%6==0){
         for(int j=0;j<=k;j++)w[j]=max(.0,w[j]+step*real(rand));
       }else{
         int j=rand()%(k+1);w[j]=max(.0,w[j]+step*real(rand));
       }
       Real s=accumulate(w.begin(),w.begin()+k,0.)/k;
       if(!s||w[k]>2*s)continue;
       for(auto &x:w)x/=s;
       Real tval=km.score(w);
       if(tval>val){val=tval;cur=w;}
       if(tval>best){best=tval;top=w;}
     }
   }
   Kummer exact(k,100000);exact.score(top,1);
 }
}
