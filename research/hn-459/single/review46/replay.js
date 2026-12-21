"use strict";
// Independent checks of the numerical estimates in the two planar papers.
// All decisive comparisons involving nonintegral quantities are exact.
function fail(t){throw Error(t);}
function ck(ok,t){if(!ok)fail(t);}
const two=n=>1n<<BigInt(n);
const abs=x=>x<0n?-x:x;
const min=(...a)=>a.reduce((u,v)=>u<v?u:v),max=(...a)=>a.reduce((u,v)=>u>v?u:v);
function floor(n,d){ck(d>0n,"denominator");return n>=0n?n/d:-((-n+d-1n)/d);}
function ceil(n,d){return -floor(-n,d);}
function root(n){
 ck(n>=0n,"radicand");if(n<=1n)return n;
 let x=two(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(x+n/x)/2n;if(y>=x)break;x=y;}
 ck(x*x<=n&&(x+1n)**2n>n,"square root");return x;
}
function gcd(x,y){while(y)[x,y]=[y,x%y];return abs(x);}
class Q{
 constructor(a,b=1n){
   a=BigInt(a);b=BigInt(b);ck(b!==0n,"denominator");
   const g=(b<0n?-1n:1n)*gcd(a,b);this.n=a/g;this.d=b/g;
 }
 add(z){z=q(z);return q(this.n*z.d+z.n*this.d,this.d*z.d);}
 sub(z){return this.add(q(z).mul(-1));}
 mul(z){z=q(z);return q(this.n*z.n,this.d*z.d);}
 div(z){z=q(z);return q(this.n*z.d,this.d*z.n);}
 pow(j){j=BigInt(j);return q(this.n**j,this.d**j);}
 lt(z){return this.sub(z).n<0n;}
 eq(z){return this.sub(z).n===0n;}
 toString(){return this.n+"/"+this.d;}
}
function q(x,b){return x instanceof Q?x:new Q(x,b);}
function upper(){
 const k=12288n,d=k*(k+1n)/2n,l=65n*k/64n,s=k*l,w=k+s,nu=q(1,two(100)),rho=q(1,two(40));
 ck(w===153366528n&&d===75503616n&&l===12480n,"moment");
 const p=q(2n*w-d).add(rho);
 for(const [a,b] of [[1n,0n],[0n,1n]]){
   const h=q((d-k)*(a+b)+k*(k*b-a)+(2n*k-d)*a+2n*s*b)
    .sub(q((2n*k-d)*b+2n*s*k*b,l)).sub(p.mul(q(l-1n,l)).mul(b));
   ck(h.eq(rho.mul(-b).mul(q(l-1n,l))),"lift exponent");
   const f=q((2n*k-d)*a+2n*s*b).sub(p.mul(q(a+l*b,l+1n)));
   ck(f.eq(q(d).sub(rho).mul(q(a+l*b,l+1n)).sub(d*a)),"crude bound");
 }
 ck((2n*k)**4096n<two(61440)&&4n*k*two(61440)<two(65536),"depth");
 ck(65n**4095n>64n**4095n*two(42)*(d+1n),"iteration");
 ck(4n*d<2n*(s-k+1n)-1n&&rho.div(2).add(nu).lt(rho.mul(q(l-1n,l))),"progress");
 ck(k*k*two(65536)<two(65600)&&d*two(67000)<two(67100),"initial");
 ck(2n+131200n<two(100)&&2n+28n*s<two(100)&&2n*l*(1n+28n*k)+14n*k+2n*w<two(100),"normalisation costs");
 const charge=rho.add(q(100n*w+50n*k,two(47))).add(q(1,two(20)));
 ck(charge.lt(q(1,180))&&charge.add(q(50,two(47))).add(q(3,two(100))).lt(q(1,160)),"inverse");
 ck(6n*k*51n<two(22)&&100n*two(13)>60n*k&&384n*k*k+58n*k*k<two(38),"prime costs");
 let E=q(1),term=q(1);for(let i=1;i<=24;i++){term=term.div(i);E=E.add(term);}
 const Eh=E.add(term.div(25).mul(q(26,25)));
 ck(q(271,100).lt(E)&&Eh.pow(20).lt(two(29))&&Eh.pow(39).lt(866n*10n**14n),"natural base");
 ck(q(271*39*4096*3,400).pow(200).n>q(271*39*4096*3,400).pow(200).d*two(3661),"line gross");
 const mg=q(753,1000).mul(two(13)).mul(q(25,16n*5n**32n)).mul(866n*10n**14n).mul(q(29,20));
 ck(mg.lt(q(52,1000))&&q(31).lt(q(16,100).sub(mg).mul(341))&&q(39*29,40).lt(29),"line net");
 ck(3n*(4n*5n**31n*two(14)+1n)<two(91)&&2*91*4<244*3,"differences");
 const kmin=two(21);
 ck(488n*kmin/two(13)+30n+42n<kmin,"determinant");
 const om=q(83,1000000);
 ck(q(1).lt(om.div(3).pow(20).mul(two(303))),"empirical moment");
 ck(q(612,100).add(q(303,10)).eq(q(3642,100))&&q(3645*4,300).lt(50),"scalar threshold");
 const large=q(1458,10).mul(w).add(two(9)+6n*two(22)+two(20)).div(two(30));
 const small=488n+4n*two(22)+2n*(204n*two(14)+52n)+5n;
 ck(small<two(26)&&small+6n*two(26)<two(30)&&large.lt(21),"transition counts");
 const rootcost=q(2n*(1n+k*(75n*two(14)+4n)+two(21)),two(30));
 ck(rootcost.lt(q(2825,100))&&q(285,10).lt(q(4*535*1333,100000)),"root");
 const tail=q(605*663,100000).sub(q(145,100n*two(23)*341n).div(om));
 ck(q(4).lt(tail)&&q(535,100).lt(om.mul(63*1024))&&q(two(21)).lt(om.mul(two(35))),"tail");
 ck(q(1,8).lt(q(4*535-21*101,100))&&4n*two(21)===2n*two(22),"excess");
 const a=1472n,b=10816n,n=two(28),C=q(a*n,4n*(n+2n*a)).mul(q(197,1000).pow(2)).sub(q(1,2)).mul(q(2,a-1n));
 const c0=q(18737,1000000),step=q(b*n,2n*(n+2n*b)*(b-1n)).mul(c0.pow(2)).sub(q(1,b-1n));
 ck(c0.lt(C)&&om.lt(step),"overlap");
 ck(q(197,1000).add(q(1,two(13))).lt(q(1972,10000)),"arc");
 ck(q(500,99).add(q(300*38,two(39))).add(q(1024*38,two(64))).lt(q(5051,1000)),"projection");
 ck(q(2,1000).lt(q(999,1000).sub(q(5051*1972,10000000)))&&q(1,two(20)).lt(q(2,49000*38)),"comparison");
 const e=258999n+26n,m=max(kmin,3n*e+1184n),h=BigInt((m-1n).toString(2).length);
 const J=63n*two(40)+two(35)*h,y=J+1400n*m+4n;
 ck(J===69990787055616n&&y===69993723068420n&&y<two(46)&&2n*y+2n<two(47),"exponent");
 console.log("moment "+w+" inverse charge "+charge+" line charge "+mg);
 console.log("large "+large+" root "+rootcost+" overlap lower "+step);
 console.log("J "+J+" exponent "+y+" headroom "+(two(46)-y));
}
function angular(){
 const T=10n**12n,N=12n*2048n,r=1732050807568n;
 ck(r*r<3n*T*T&&(r+1n)**2n>3n*T*T,"sqrt3");
 let total=0n,n=0;
 for(let j=0n;j<2048n;j++){
   const a=j,b=j+1n,d=N*N+a*a,e=N*N+b*b;
   const D=T*145n*256n*d*e,w=D*143n/145n;
   const lo=(N*N-b*b)*D/e,hi=(N*N-a*a)*D/d;
   const g=2n*r*N*a*D/(T*d),h=2n*(r+1n)*N*b*D/(T*e);
   const u=lo-w,v=hi-w;
   if(2n*u*8192n<24n*w||g<=2n*(D-w)+3n*v)continue;
   const j1=(lo-h)/2n,j2=(lo+g)/2n,p=w-g/2n;
   const L=x=>root(3n*(D*D-x*x)*T*T/(D*D))*(D/T)-w/2n;
   for(let i=0n;i<64n;i++){
     const x=u*i/128n,y=v*(i+1n)/128n;
     ck(0n<p-x&&p+y<D&&x<=y,"radical domain");
     const R=L(p+y),S=L(p-x);
     const low=max(-j2-x,-R-3n*u/2n,-S+3n*v/2n,y-j1);
     const high=min(j1+x,j2-y,R-3n*v/2n,S+3n*u/2n);
     if(high>low){n++;total+=(high-low)*2n*u*T*N*N/(D*D*e);}
   }
 }
 const J=q(total,T*64n*N);
 ck(n===93588&&J.eq(q(195079346632099n,524288000000000000n)),"angular lower integral");
 function at(z,n){let s=q(0);for(let i=0;i<n;i++)s=s.add(q(i%2?-1:1,BigInt(z)**BigInt(2*i+1)*BigInt(2*i+1)));return s;}
 const w=q(143,145),s=q(24,145),pl=at(5,10).mul(16).sub(at(239,11).mul(4)),ph=at(5,11).mul(16).sub(at(239,10).mul(4));
 function bound(t,h){
   return w.mul(s).mul(q(7,4)).add(q(1,4).sub(w.pow(2).mul(2)).mul(t))
    .add(w.pow(2).mul(2).add(q(1,2)).mul(ph).div(6))
    .sub(w.pow(2).mul(q(5,4)).sub(w.mul(q(3,2))).add(1).mul(h));
 }
 const denom=pl.mul(w.pow(2));
 const p=bound(at(12,8).mul(2),q(r,T)).sub(J.div(2)).mul(4).div(denom),th=q(10917,1000000);
 ck(p.lt(th)&&th.mul(458).lt(5),"459 pairs");
 const r0=q(17320508,10000000),B=at(12,5).mul(2).sub(w.mul(s)).sub(q(1).sub(w).pow(2).mul(r0)).div(2);
 const pn=bound(at(12,4).mul(2),r0).add(B.div(2)).mul(4).div(denom);
 ck(r0.pow(2).lt(3)&&pn.lt(q(241,20000))&&q(6).sub(q(241,20000).mul(464)).eq(q(511,1250)),"placement probability");
 console.log("angular "+n+" "+J+" unit pairs 459 probability > 511/1250");
}

// Table 1 of the lower manuscript, in row order (includes the special last row).
const coef=[
  [36713,-45573,0,0,0,0],
  [43503,-19658,0,0,0,0],
  [36712,-16549,-6304,-481,-6328,49],
  [28590,-13862,-10261,-1276,3934,1221],
  [20192,-10917,-8266,-2256,14139,3814],
  [12470,-7753,-698,-3160,15924,8429],
  [6932,-4781,7378,-3380,-22525,14803],
  [4202,-1936,12320,-2500,-47500,17974],
  [4592,389,9099,-261,-55710,20752],
  [7008,1483,2500,2635,-47500,17471],
  [9713,1355,-2500,4991,-37500,15317],
  [10735,1235,-2500,5603,-7500,7500],
  [9072,2500,8726,4392,32500,2500],
  [6660,3968,14822,2933,37500,-2012],
  [4002,6177,22500,1584,37500,-5764],
  [1658,10443,32500,1927,-37500,-6378],
  [1446,11302,23082,3748,-47500,-2500],
  [-2500,80000,-80000,17500,-80000,-80000],
  [-7500,62116,-2500,17500,80000,-62500],
  [-2025,17344,32500,10201,22500,42450],
  [-5288,17500,17027,7405,32500,17500],
  [-6442,17899,12500,8189,47500,22500],
  [-22500,72500,11388,-11178,-80000,-72500],
  [-17500,68714,80000,14852,-80000,-47500],
  [-19806,57500,57500,19607,80000,-52500],
  [-24623,47500,32500,27500,80000,27500],
  [-42500,66746,-12500,-10024,80000,4664],
  [-42500,67500,47884,-5517,80000,80000],
  [-39423,80000,-67500,-6616,80000,80000],
  [-37500,80000,80000,-4424,-80000,80000],
  [-37500,80000,-80000,22500,-80000,-80000],
  [-47500,80000,-80000,-22500,80000,-80000],
  [-49523,72500,-80000,-26187,80000,80000],
  [-52500,60578,-80000,-27500,80000,80000],
  [2500,2500,2500,2500,7500,2500]
].map(r=>r.map(BigInt));
const D=two(20),Y=10000n*D,P=10n**9n,Z=84n*83n*10000n;
const base=[9326n,9160n,1217n,6529n,100n,332n];
const W=base.map((n,j)=>n*Z/(10000n*[84n,84n,83n,42n,83n,42n][j]));
const unit=coef[34].map(x=>x*D),G=q(1197,100000),scale=Z*Y*Y*P;
const T=[7n,38n],L=[6n,3n],E2=[3n,6n];
function phiBounds(x,t){
 // Different evaluation from the supplied verifier. Recur on each positive
 // term of the Bessel series with two-sided directed fixed-point rounding.
 const big=10n**48n,u=x*x*t*t,v=D*D*400n;
 let lo=0n,hi=0n,a=big,b=big;
 for(let j=1n;j<=55n;j++){
    a=a*u/(v*j*j);b=ceil(b*u,v*j*j);
    if(j%2n){if(j!==55n)lo+=a;hi+=b;}
    else {lo-=b;hi-=a;}
 }
 ck(0n<=lo&&lo<=hi,"Bessel interval");return [lo,hi];
}
const denom=T.map((t,i)=>{
 const [a,b]=phiBounds(D,t);
 ck(10n*L[i]*a>t*10n**48n&&200n*E2[i]*a>t*t*10n**48n,"derivatives");
 return [a,b];
});
const phiCache=new Map();
function phi(x){
 if(phiCache.has(x))return phiCache.get(x);
 const z=T.map((t,i)=>{
   const [a,b]=phiBounds(x,t),lo=P*a/denom[i][1],hi=ceil(P*b,denom[i][0]);
   ck(hi-lo<=2n,"precision");return [lo,hi];
 });
 phiCache.set(x,z);return z;
}
function row(x,far){
 let y=far?4n*(x-2n*D):8n*x;
 let i=min(y/D,15n),s=y-i*D;
 const j=Number(i)+(far?17:0);
 ck(0n<=s&&s<=D&&j>=0&&j<33,"interpolation");
 return coef[j].map((c,l)=>(D-s)*c+s*coef[j+1][l]);
}
function cheb(x,y){
 ck(abs(x)<=y&&y>0n,"argument");
 const xx=x*x,yy=y*y;
 return [floor(P*(2n*xx-yy),yy),floor(P*x*(4n*xx-3n*yy),y*yy),
   floor(P*(8n*xx*xx-8n*xx*yy+yy*yy),yy*yy),
   floor(P*x*(16n*xx*xx-20n*xx*yy+5n*yy*yy),y*yy*yy)];
}
function boundW(c,x,y,far,one,N){
 const m=(x+y)/2n,h=y-m;
 const radial=phi(m).map(([a,b],i)=>[max(0n,a-ceil(L[i]*h*P,D)),b+ceil(L[i]*h*P,D)]);
 const R=one?[unit]:[row(x,far),row(y,far)];
 if(!one)for(let z=(x/(D/8n)+1n)*D/8n;z<y;z+=D/8n)R.push(row(z,far));
 const t=N===85n?9893n:10000n,v=10000n;
 const eta=N===85n?-346n:-330n;
 const u=N===85n?[64690n,159215n]:[65000n,160000n];
 let a=(c+2n*BigInt(far))*scale*2n*t*v-2n*t*scale*eta*BigInt(one);
 const b1=c?cheb(2n*D*D-m*m,2n*D*D):[],b2=c?cheb(m,2n*D):[];
 let tri=-scale*G.n/G.d;
 for(let j=0;j<6;j++){
   const l=min(...R.map(r=>r[j])),r=max(...R.map(z=>z[j])),k=BigInt(j);
   if(j<2){
     const [p,z]=radial[j],e=u[j]*D;
     const sq=max((e+l)**2n,(e+r)**2n);
     a+=2n*W[j]*(N*t*t*c*Y*Y*(p-2n*P)-v*v*z*sq);
     // K(r,1) radial factor is f(r)*phi(r)+f(1)*(2-phi(r)).
     tri+=Y*W[j]*(min(l*p,l*z,r*p,r*z)+unit[j]*(2n*P-z));
   }else{
     a-=2n*W[j]*max(l*l,r*r)*P*v*v;
     if(c){
        const dr=ceil(2n*k*k*P*h,D),dz=ceil(k*k*P*h,2n*D);
        const p1=max(-P,b1[j-2]-dr),q1=min(P,b1[j-2]+1n+dr),p2=max(-P,b2[j-2]-dz),q2=min(P,b2[j-2]+1n+dz);
        const twice=k%2n?N:2n*(N-1n);
        a-=W[j]*twice*c*Y*Y*q1*t*t;
        tri+=Y*W[j]*(min(l*p2,l*q2,r*p2,r*q2)+unit[j]*p1);
     }
   }
 }
 const beta=N===85n?-35140n:-35137n;
 return a+2n*t*v*c*(one?1n:2n)*tri-2n*t*scale*beta;
}
function pair(N,c,far=false){
 let count=0,maxDepth=0;
 function total(x,y,one){
   let z=boundW(c,x,y,far,one,N);
   if(c===2n)z+=boundW(c,root(4n*D*D-y*y),min(2n*D,root(4n*D*D-x*x)+1n),false,false,N);
   return z;
 }
 function visit(a,b,d){
   if(total(a,b,false)>=0n){count++;maxDepth=Math.max(maxDepth,d);return;}
   ck(b-a>1n,"unresolved pair "+[a,b,c,far]);let h=(a+b)/2n;
   visit(a,h,d+1);visit(h,b,d+1);
 }
 if(!far)ck(total(D,D,true)>=0n,"unit case");
 visit(far?2n*D:0n,far?6n*D:N===85n&&c===2n?root(2n*D*D)+1n:2n*D,0);
 console.log("pairs "+[N,c,far,count,maxDepth].join(" "));return count;
}
function curvature(x,far){
 const a=row(x,far),b=row(x+D/8n,far);
 let sum=q(0);
 for(let j=0;j<6;j++){
   const m=q(max(abs(a[j]),abs(b[j])),Y),d=q(abs(a[j]-b[j])*8n,Y);
   let term;
   if(j<2)term=d.mul(4n*L[j]).add(m.mul(2n*E2[j]));
   else if(x===0n){ck(m.n===0n,"zero angular row");continue;}
   else{
     const h=q(D,x),V=h.mul(2).add(2),K=V.mul(2).add(1).mul(h),s=j*j;
     term=d.mul(2*s).mul(V).add(m.mul(K.mul(s).add(V.pow(2).mul((s*s-s)/3))));
   }
   sum=sum.add(term.mul(q(W[j],Z)));
 }
 return sum;
}
function triples(){
 const cur=Array.from({length:48},(_,i)=>curvature(BigInt(i)*D/8n,i>=16));
 const scale3=Z*Y*P;
 const cache=new Map();
 function corner(x,y,fx,fy){
   const key=[x,y,fx,fy].join(",");
   if(cache.has(key))return cache.get(key);
   const p=row(x,fx),r=row(y,fy),u=phi(x),v=phi(y);
   let val=0n;
   for(let j=0;j<2;j++){
      const diff=p[j]-r[j];
      val+=W[j]*((p[j]+r[j])*P+min(diff*(u[j][0]-v[j][1]),diff*(u[j][1]-v[j][0])));
   }
   for(const [a,b,s] of [[x,y,p],[y,x,r]]){
      if(a===0n){ck(s.slice(2).every(t=>!t),"zero");continue;}
      const C=cheb(D*D+a*a-b*b,2n*D*a);
      for(let j=2;j<6;j++)val+=W[j]*(s[j]*C[j-2]+min(0n,s[j]));
   }
   cache.set(key,val);return val;
 }
 let leaves=0,vis=0,depth=0;
 function visit(x,y,h,fx,fy,d,M){
    if(abs(x-y)>D+h||x+y+2n*h<D)return;
    vis++;
    const target=G.add(M.mul(q(h*h,4n*D*D))).mul(scale3);
    for(const i of [x,x+h])for(const j of [y,y+h]){
       if(abs(i-j)>D||i+j<D)continue;
       if(target.lt(corner(i,j,fx,fy)))continue;
       ck(h>1n,"unresolved polygon");const u=h/2n;
       for(const r of [0n,u])for(const t of [0n,u])visit(x+r,y+t,u,fx,fy,d+1,M);
       return;
    }
    leaves++;depth=Math.max(depth,d);
 }
 for(let i=0;i<48;i++)for(let j=i;j<48;j++)visit(BigInt(i)*D/8n,BigInt(j)*D/8n,D/8n,i>=16,j>=16,0,cur[i].add(cur[j]));
 console.log("triangles "+[leaves,vis,depth].join(" "));
 ck(leaves===26184&&vis===35219&&depth===6,"triangle counts");
}
function cross(){
 let H=q(0);for(let i=0;i<6;i++)H=H.add(q((i<2?2n:1n)*unit[i]*W[i],Y*Z));
 ck(H.eq(q(20643,1328000)),"central value");
 for(let n=82;n<=85;n++){
   const journal=m=>q(n*(n-1)).sub(q(4*(37*m-155*(n-2)),9));
   const conf=m=>q(n*(n-1)).sub(q(4*(73*m-305*(n-2)),18));
   const m=n===85?459:458,young=n===85;
   const elementary=n===82?22*m-66*n:20*m-55*n+12*(n-6);
   ck(journal(m).lt(elementary)&&conf(m).lt(elementary),"diameter");
   if(n===82)continue;
   const t=young?q(9893,10000):q(1),u=young?[q(64690,10000),q(159215,10000)]:[q(13,2),q(16)];
   const bulk=young?85:84;
   let coeff=H.mul(2).add(G.mul(n-2)).add(q(young?-346:-330,10000));
   for(let i=0;i<6;i++){
     const v=i<2?u[i].mul(n).sub(t.mul(bulk)).mul(2):t.mul(i%2?q(-bulk,2):q(1-bulk));
     coeff=coeff.add(q(W[i],Z).mul(v));
   }
   const lower=j=>coeff.mul(j).add(q(young?-35140:-35137,10000).mul(n*(n-1)/2));
   if(young){
      ck(coeff.eq(q(3804238486867n,99600000000n)),"rescaled linear coefficient");
      ck(lower(464).lt(journal(464))&&journal(465).lt(lower(465))&&lower(465).lt(conf(465))&&conf(466).lt(lower(466)),"order 85");
   }else ck(q(5100).lt(lower(m))&&!q(5100).lt(conf(m))&&!q(5100).lt(journal(m)),"order 83 or 84");
   console.log("n "+n+" D "+coeff+" lower "+lower(young?465:m));
 }
}
function main(){
 upper();angular();cross();triples();
 for(const n of [84n,85n]){
   const counts=[pair(n,0n),pair(n,1n),pair(n,2n),pair(n,0n,true)];
   ck(counts.join(",")===(n===84n?"231,4309,10298,599":"483,10524,17334,1062"),"pair counts");
 }
 console.log("PASS");
}
main();
