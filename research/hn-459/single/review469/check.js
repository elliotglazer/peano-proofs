"use strict";
// Independent interval check for 470 pairs at order 86. Input is the pinned biased.txt.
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
function review(data) {
 const [[K],[gamma,beta,eta],A,B,...coef]=data.trim().split(/\r?\n/).map(x=>x.trim().split(/\s+/).map(BigInt));
 ck(K===32n&&A.length===2&&B.length===5&&coef.length===131&&coef.every(r=>r.length===7),'input');
 const D=two(25),H=10000000n,Y=H*D,P=10n**9n,N=86n,Z=N*85n*H*2n*1161n;
 const den=[N,N,43n,85n,43n,85n,43n];
 const W=A.concat(B).map((x,j)=>x*Z/(H*den[j]));
 ck(W.every((x,j)=>x>0n&&x*H*den[j]===A.concat(B)[j]*Z),'weights');
 const unit=coef[130].map(x=>x*D),G=q(gamma,H),scale=Z*Y*Y*P;
 const L=[12n,3n],E2=[2n,6n],lin=[31n*Y/5n,16n*Y];
 function bessel(x){
   // Directed fixed point intervals at each multiplication by
   // (191 x / (100 D))^2 / j^2. Keep two consecutive partial sums.
   const radix=10n**48n,v=10000n*D*D,p=191n**2n*x*x;
   let lo=0n,hi=0n,a=radix,b=radix;
   for(let j=1n;j<=55n;j++){
      a=a*p/(v*j*j);b=ceil(b*p,v*j*j);
      if(j%2n){if(j!==55n)lo+=a;hi+=b;}
      else{lo-=b;hi-=a;}
   }
   ck(0n<=lo&&lo<=hi&&p<55n*55n*v,'Bessel interval');return [lo,hi];
 }
 const [d0,d1]=bessel(D);
 ck(d0*150n>191n*10n**48n&&d0*30000n>191n**2n*10n**48n,'derivatives');
 const cachePhi=new Map();
 function phi(x){
   let z=cachePhi.get(x);
   if(!z){
     const [a,b]=bessel(x),lo=P*a/d1,hi=ceil(P*b,d0);
     ck(hi-lo<=2n,'precision');
     z=[[P*x*x/(D*D),ceil(P*x*x,D*D)],[lo,hi]];
     cachePhi.set(x,z);
   }
   return z;
 }
 function row(x,far){
   let y=far?16n*(x-2n*D):32n*x;
   let i=min(y/D,63n),s=y-i*D;
   const j=Number(i)+(far?65:0);
   ck(0n<=s&&s<=D&&j>=0&&j<129,'interpolation');
   return coef[j].map((c,l)=>(D-s)*c+s*coef[j+1][l]);
 }
 function cheb(x,y){
   ck(abs(x)<=y&&y>0n,'argument');
   const xx=x*x,yy=y*y;
   return [floor(P*x,y),floor(P*(2n*xx-yy),yy),floor(P*x*(4n*xx-3n*yy),y*yy),
     floor(P*(8n*xx*xx-8n*xx*yy+yy*yy),yy*yy),
     floor(P*x*(16n*xx*xx-20n*xx*yy+5n*yy*yy),y*yy*yy)];
 }
 function interval(c,x,y,far,one){
   const m=(x+y)/2n,h=y-m;
   const radial=phi(m).map(([a,b],i)=>[max(0n,a-ceil(L[i]*h*P,D)),b+ceil(L[i]*h*P,D)]);
   const R=one?[unit]:[row(x,far),row(y,far)];
   if(!one)for(let z=(x/(D/K)+1n)*D/K;z<y;z+=D/K)R.push(row(z,far));
   let a=(c+2n*BigInt(far))*scale-scale/H*(beta+eta*BigInt(one));
   const b1=c?cheb(2n*D*D-m*m,2n*D*D):[],b2=c?cheb(m,2n*D):[];
   let tri=-scale/H*gamma-scale/(1161n*D*D)*max(0n,y*y-3n*D*D);
   for(let j=0;j<7;j++){
     const l=min(...R.map(r=>r[j])),r=max(...R.map(z=>z[j])),k=BigInt(j-1);
     if(j<2){
       const [p,z]=radial[j],e=lin[j];
       a+=W[j]*(N*c*Y*Y*(p-2n*P)-z*max((e+l)**2n,(e+r)**2n));
       tri+=Y*W[j]*(min(l*p,l*z,r*p,r*z)+unit[j]*(2n*P-z));
     }else{
       a-=W[j]*max(l*l,r*r)*P;
       if(c){
         const dr=ceil(2n*k*k*P*h,D),dz=ceil(k*k*P*h,2n*D);
         const p1=max(-P,b1[j-2]-dr),q1=min(P,b1[j-2]+1n+dr);
         const p2=max(-P,b2[j-2]-dz),q2=min(P,b2[j-2]+1n+dz);
         a-=W[j]*den[j]*c*Y*Y*q1;
         tri+=Y*W[j]*(min(l*p2,l*q2,r*p2,r*q2)+unit[j]*p1);
       }
     }
   }
   return a+c*(one?1n:2n)*tri;
 }
 function pair(c,far=false){
   let count=0,maxDepth=0;
   function total(x,y,one){
     let z=interval(c,x,y,far,one);
     if(c===2n)z+=interval(c,root(4n*D*D-y*y),min(2n*D,root(4n*D*D-x*x)+1n),false,false);
     return z;
   }
   function visit(a,b,d){
     if(total(a,b,false)>=0n){count++;maxDepth=Math.max(maxDepth,d);return;}
     ck(b-a>1n,'unresolved pair '+[a,b,c,far]);let h=(a+b)/2n;
     visit(a,h,d+1);visit(h,b,d+1);
   }
   if(!far)ck(total(D,D,true)>=0n,'unit case');
   visit(far?2n*D:0n,far?6n*D:c===2n?root(2n*D*D)+1n:2n*D,0);
   console.log('pairs '+[c,far,count,maxDepth].join(' '));return count;
 }
 function curvature(x,far){
   const a=row(x,far),b=row(x+D/K,far);
   let sum=q(0);
   for(let j=0;j<7;j++){
     const m=q(max(abs(a[j]),abs(b[j])),Y),d=q(abs(a[j]-b[j])*K,Y);
     let term;
     if(j<2)term=d.mul(4n*L[j]).add(m.mul(2n*E2[j]));
     else if(x===0n){ck(m.n===0n,'zero angular row');continue;}
     else{
       const h=q(D,x),V=h.mul(2).add(2),T=V.mul(2).add(1).mul(h),s=(j-1)**2;
       term=d.mul(2*s).mul(V).add(m.mul(T.mul(s).add(V.pow(2).mul((s*s-s)/3))));
     }
     sum=sum.add(term.mul(q(W[j],Z)));
   }
   return sum;
 }
function triples(){
 const cur=Array.from({length:192},(_,i)=>curvature(BigInt(i)*D/32n,i>=64));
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
      for(let j=2;j<7;j++)val+=W[j]*(s[j]*C[j-2]+min(0n,s[j]));
   }
   val-=scale3/(1161n*D*D)*max(0n,abs(x*x-y*y)-2n*D*D);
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
 for(let i=0;i<192;i++)for(let j=i;j<192;j++)visit(BigInt(i)*D/32n,BigInt(j)*D/32n,D/32n,i>=64,j>=64,0,cur[i].add(cur[j]).add(q(2,1161)));
 console.log("triangles "+[leaves,vis,depth].join(" "));
 ck(leaves===170820&&vis===227221&&depth===5,"triangle counts");
}

 function crossing(){
   const h=q(unit.reduce((a,b,j)=>a+b*W[j]*(j<2?2n:1n),0n),Y*Z);
   const slope=G.add(q(2n*(W[0]*lin[0]+W[1]*lin[1]),Z*Y));
   const intercept=h.mul(2).add(q(eta-2n*gamma-2n*(A[0]+A[1])-B.reduce((x,y)=>x+y),H));
   console.log('H '+h+' slope '+slope+' intercept '+intercept);
   const denominator=1161n*D*D;
   ck(scale%denominator===0n&&(Z*Y*P)%denominator===0n,'exact penalty');
   const x=q(2331,1000);
   const f=x.div(2).sub(x.pow(3).div(24)).add(x.pow(5).div(720)).sub(x.pow(7).div(40320)).add(x.pow(9).div(3628800));
   const d=q(1,2).sub(x.pow(2).div(8)).add(x.pow(4).div(144)).sub(x.pow(6).div(5760)).add(x.pow(8).div(403200));
   const t=y=>f.add(d.mul(q(y).sub(x)));
   ck(t(0).lt(q(72431,100000))&&t(3).lt(q(72473,100000)),'cosine tangent');
   console.log('tangent endpoints '+t(0)+' '+t(3));
   const dn=slope.mul(86).add(intercept),j=m=>q(86*85).sub(q(4*(37*m-155*84),9));
   ck(q(0).lt(dn)&&j(470).eq(q(48310,9)),'D(86) and crossing limit');
   console.log('D(86) '+dn);
   for(const m of [470,469]){
       const gain=q(4,27).mul(q(m).sub(q(29*22*86,40*7)));
       const lower=dn.mul(m).add(q(beta,H).mul(86*85/2));
       const margin=lower.add(gain).sub(j(m));
       ck(m===470?q(0).lt(margin):margin.lt(0),'crossing');
       console.log('m '+m+' lower '+lower+' gain '+gain+' journal '+j(m)+' margin '+margin);
   }
   const gap=q(20*470-55*86+12*(86-6)).sub(j(470));
   ck(q(0).lt(gap),'large diameter');
   console.log('large diameter margin '+gap);
 }
 crossing();
 triples();
 const counts=[pair(0n),pair(1n),pair(2n),pair(0n,true)];
 ck(counts.join(',')==='1850,100580,106209,38504','pair counts');
 console.log('PASS');
}
if(typeof module!=='undefined'&&require.main===module){
  const p=require('path'),fs=require('fs');
  review(fs.readFileSync(p.join(__dirname,'../../lower/eighty-six/five/after466/limit469/biased.txt'),'utf8'));
}
