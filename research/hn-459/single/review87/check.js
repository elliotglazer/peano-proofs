"use strict";
/* Independent verification of the order-86 witness.
 * Run with node check.js /path/to/witness.txt
 * All scalar calculations are integral. The scaled rounded quantities
 * at triangular grid nodes have the explicit error bound in REVIEW.md.
 */
function main(data,report){
 const fail=m=>{throw new Error(m)};
 function requireOK(actual,why){if(!actual)fail(why)}
 const B=2**25,b=BigInt(B);
 const natural=t=>{const n=Number(t); requireOK(n>=0&&Number.isSafeInteger(n),"size");return n};
 function up(m,n){requireOK(m>=0n&&n>0n,"up");return (m+n-1n)/n}
 function closest(m,n){return Number(m<0n?-((-m+n/2n)/n):(m+n/2n)/n)}
 function ceilroot(n){
   if(n===0n)return 0n;
   let h=1n<<BigInt(Math.ceil(n.toString(2).length/2));
   for(;;){const g=(h+n/h)/2n;if(g>=h)return h*h===n?h:h+1n;h=g}
 }
 const lines=data.trimEnd().split("\n").map(s=>s.trim().split(/\s+/).map(BigInt));
 let line=0;
 function get(n){const o=lines[line++];requireOK(o.length===n,"row "+line);return o}
 const [K,D,N,P]=get(4),[bd,beta,eta]=get(3),[qd,...q]=get(35);
 requireOK(K===10n&&D===16n&&N===96n&&P===10n**17n,"header");
 requireOK(bd===10000n&&beta===-39422n&&eta===423526n&&qd===10n**9n,"data");
 requireOK(q.every(x=>x>=0n&&x<4n*qd),"nonnegative q");
 function sq(row){return row.reduce((x,y)=>x+y*y,0n)}
 function maxsq(rows){return rows.reduce((v,r)=>sq(r)>v?sq(r):v,0n)}
 function diff(rows){return rows.slice(1).map((v,j)=>v.map((a,h)=>a-rows[j][h]))}
 const items=[],sizes=[],controls=[];
 for(let k=0;k<=10;k++){
   const [index,width]=get(2),m=natural(width);
   requireOK(index===BigInt(k)&&m>=1&&m<=5,"index");
   const U=get(m),S=[];
   for(let i=0;i<96;i++){
     const t=get(6*m);
     const R=Array.from({length:6},(_,j)=>t.slice(m*j,m*(j+1)));
     if(i)requireOK(S[i-1][5].every((a,u)=>a===R[0][u]),"discontinuity");
     S.push(R);
   }
   S.push([U]);
   items.push(S);sizes.push(m);
   controls.push(S.map(H=>[ceilroot(maxsq(H)),5n*ceilroot(maxsq(diff(H))),20n*ceilroot(maxsq(diff(diff(H))))]));
 }
 requireOK(line===lines.length&&sizes.reduce((a,x)=>a+x,0)===30,"length");
 report("dimensions",sizes.join(","),"knots",95*11,"q",q.length);
 const R=i=>i===96?16:i+1,lower=i=>i===96?16:i;
 const A=Array(97).fill(0n),J=Array(97).fill(0);
 const H=Array.from({length:97},()=>Array(97).fill(0)),flat=Array.from({length:97},()=>Array(97));
 let maxA=0n,maxAQ=0n;
 for(let a=0;a<97;a++){
   const r=BigInt(R(a));
   for(let l=0;l<=10;l++){
     const k=BigInt(l),[e,f,g]=controls[l][a];
     const nonneg=d=>r**(d<0n?0n:d);
     A[a]+=up(b*r**(2n*k)*e*e,P**2n*256n**k);
     const norm=2n*k*(2n*k-1n)*nonneg(2n*k-2n)*e*e+
      8n*k*nonneg(2n*k-1n)*e*f+2n*nonneg(2n*k)*(e*g+f*f);
     if(a!==96)J[a]+=natural(up(256n*b*norm,84n*P**2n*256n**k));
   }
   requireOK(a===96?A[a]<4n*b:25n*A[a]<4n*b,"A");
   const Q=a===96?q[33]:a>32?0n:a===32||q[a]>q[a+1]?q[a]:q[a+1];
   const AQ=up(b*Q,qd)+A[a];
   requireOK(AQ<5n*b,"q+A");
   if(a!==96&&A[a]>maxA)maxA=A[a];if(AQ>maxAQ)maxAQ=AQ;
   for(let c=a;c<97;c++){
     const s=BigInt(R(c)),p=r*s,x=r+s;
     const F=[];
     for(let l=0;l<=10;l++){
       const k=BigInt(l),[e,f,g]=controls[l][a],[E,F1,G]=controls[l][c];
       const weight=v=>natural(up(256n*b*v,P**2n*256n**k));
       const pp=j=>k<j?1n:p**(k-j);
       const m=e*E,n=f*E+e*F1,o=g*E+e*G;
       const L=k*k*pp(1n),V=k*(k-1n)*pp(2n)/2n;
       const LL=k*k*(k*k-1n)*pp(2n)/3n,LV=k*k*(k-1n)*(k-2n)*pp(3n)/6n;
       const VV=k*(k-1n)*(k-2n)*(k-3n)*pp(4n)/12n;
       const h=pp(0n)*(o+2n*f*F1)+4n*x*n*(L+p*V)+m*(3n*L+2n*(x*x+2n*p)*V+4n*x*x*(LL+2n*p*LV+p*p*VV));
       H[a][c]+=weight(h);
       if(l<2)F.push(weight(l===0?o:p*o+2n*(r*f*E+s*e*F1)+3n*m),0,0,0);
       // For k >= 2 the derivative of (rs)^k in r supplies s.
       // At k = 1 the direct derivative of L in r supplies r.
       else F.push(weight(pp(0n)*o+2n*k*pp(1n)*(s*f*E+r*e*F1)+k*(k-1n)*(x*x-2n*p)*pp(2n)*m),
                    weight(2n*pp(1n)*n+2n*(k-1n)*x*pp(2n)*m),
                    weight(3n*pp(1n)*m),weight(3n*pp(2n)*m));
     }
     H[c][a]=H[a][c];flat[a][c]=flat[c][a]=F;
   }
 }
 report("scale",B,"ordinary A",String(maxA),"special A",String(A[96]),"q+A",String(maxAQ));
 report("H",Math.max(...H.flat()),"J",Math.max(...J));
 // Heron's product yields a lower bound on sin^2 of the included angle.
 function pure(a,c,d){
   const x=R(a),y=R(c),z=R(d),i=lower(a),j=lower(c),l=lower(d);
   let H2=(i+j+l)*Math.max(0,i+j-z)*Math.max(0,j+l-x)*Math.max(0,l+i-y);
   const den=4*x*x*y*y;
   if(H2>den)H2=den;
   const F=flat[a][c];let out=F[0]+F[4];
   for(let k=2;k<=10;k++){
     const kk=k*k;
     let L=k,T=kk;
     while(L<T){const u=(L+T)>>1;if(u*u*H2>=kk*den)T=u;else L=u+1}
     let V=kk*(kk-1)/3;
     if(H2){const n=(kk+L)*den;
       const v=Math.ceil(n/H2);
       requireOK(Number.isSafeInteger(v)&&v*H2>=n,"division");
       if(v<V)V=v;
     }
     const j=4*k;
     out+=F[j]+(F[j+1]*z+F[j+2])*L+F[j+3]*z*z*V;
   }
   requireOK(Number.isSafeInteger(out),"Hessian range");
   return out;
 }
 function raw(i,n){
   const u=n/16n,magic=i===-1n,t=magic?n:i;
   const a=magic?96:Math.min(95,Number(i/u)),v=magic?0n:i-BigInt(a)*u;
   const U=P*u**5n;
   const w=[1n,5n,10n,10n,5n,1n].map((x,j)=>x*(u-v)**BigInt(5-j)*v**BigInt(j));
   let q0=magic?q[33]*u:t>2n*n?0n:t===2n*n?q[32]*u:(u-v)*q[a]+v*q[a+1];
   const q1=q0*(U/(qd*u));
   requireOK(U%(qd*u)===0n&&U%bd===0n,"division in data");
   const W=items.map(row=>row[a][0].map((_,h)=>row[a].reduce((val,r,j)=>val+w[j]*r[h],0n)));
   const Y=W.map((block,k)=>block.map(z=>z*t**BigInt(k)*n**BigInt(10-k)));
   const Z=U*n**10n;
   const f=(beta+(magic?eta:0n))*(Z**2n/bd)+q1*U*n**20n+
     Y.reduce((z,R)=>z+sq(R),0n)-(t>2n*n?2n*Z*Z:0n);
   return {t,W,Y,Z,U,f,q:q1*U*n**20n};
 }
 const nodes=new Map();
 function vertex(i){
   // Distances at nodes are i/1024. The sole exceptional index is -1.
   let o=nodes.get(i);if(o)return o;
   const y=raw(BigInt(i),1024n);
   const v=y.Y.flat().map(x=>closest(x*b,y.Z));
   const f=closest(y.f*b,84n*y.Z*y.Z);
   requireOK([...v,f].every(x=>Number.isSafeInteger(x)&&Math.abs(x)<2*B),"entry range");
   o={v,f,r:Number(y.t),r2:Number(y.t**2n)};
   nodes.set(i,o);return o;
 }
 function angle(u,v,w){
   const den=2*u.r*v.r,top=(u.r2+v.r2-w.r2)*B;
   const z=den===0?0:Math.round(top/den);
   if(Math.abs(z)>B||Math.abs(top-z*den)*2>den)fail("rounded cosine");
   let old=z,current=B,at=0,out=0;
   for(let k=0;k<=10;k++){
     const end=at+sizes[k];
     let dot=0;
     for(;at<end;at++)dot+=u.v[at]*v.v[at];
     out+=current*Math.round(dot/B);
     const next=Math.round((2*z*current)/B)-old;
     old=current;current=next;
   }
   return Math.round(out/B);
 }
 const bound=170;
 function triples(unit){
   const tested=Array(7).fill(0),split=tested.slice(),worst=tested.map(()=>-1000*B);
   let saved=new Map(),count=0,minGap=Number.MAX_SAFE_INTEGER;
   function value(i,j,k){
     const id=(i*6145+j)*6146+k+1;
     let x=saved.get(id);
     if(x!==undefined)return x;
     const a=vertex(i),c=vertex(j),d=vertex(k);
     x=a.f+c.f+d.f+angle(a,c,d)+angle(c,d,a)+angle(d,a,c);
     if(x>=-bound)fail(["vertex",i,j,k,x].join(" "));
     count++;saved.set(id,x);return x;
   }
   // Coordinates at every level share a denominator of 1024.
   function visit(i,j,k,h,level,F,E){
     if(i>j||(!unit&&j>k))return;
     const u=i+h,v=j+h,w=unit?k:k+h;
     if(u+v<k||u+w<j)return;
     tested[level]++;
     let M=-1000*B;
     const complete=i+j>=w&&i+k>=v&&j+k>=u;
     for(let x=i;x<=u;x+=h)for(let y=j;y<=v;y+=h)for(let z=k;z<=w;z+=h){
       if(x+y<z||x+z<y||y+z<x)continue;
       M=Math.max(M,value(x,y,unit?-1:z));
     }
     if(M===-1000*B)fail("empty");
     worst[level]=Math.max(worst[level],M);
     const scale=8*(1024/h)**2;
     const spare=-(M+bound)*scale-(complete?F:E);
     requireOK(Number.isSafeInteger(spare),"spare");
     if(spare>0){requireOK(Number.isSafeInteger(spare*h*h),"gap");minGap=Math.min(minGap,spare*h*h);return}
     if(h===1)fail(["inconclusive",i,j,k,h,F,E,M].join(" "));
     split[level]++;
     const m=h/2;
     for(let x=i;x<u;x+=m)for(let y=j;y<v;y+=m)for(let z=k;z<=(unit?k:k+m);z+=m)
       visit(x,y,z,m,level+1,F,E);
   }
   for(let a=0;a<96;a++){
     saved=new Map();
     for(let c=a;c<96;c++)for(let d=unit?96:c;d<=(unit?96:95);d++){
       if(R(a)+R(c)<lower(d)||R(a)+R(d)<lower(c))continue;
       const j=J[a]+J[c]+J[d];
       const F=j+pure(a,c,d)+pure(c,d,a)+pure(d,a,c);
       const E=j+H[a][c]+H[c][d]+H[d][a];
       requireOK(Number.isSafeInteger(F)&&Number.isSafeInteger(E),"bound");
       visit(64*a,64*c,64*lower(d),64,0,F,E);
     }
   }
   report(unit?"unit":"ordinary","distinct node evaluations by slab",count,"margin units 2^-48",minGap);
   for(let r=0;r<7;r++)if(tested[r])report(16*(1<<r),"tested",tested[r],"refined",split[r],"maximum",worst[r]);
 }
 triples(false);triples(true);
 function pairs(D){
   const n=BigInt(D),star=raw(-1n,n);
   const U=84n*star.Z*star.Z;
   function cyclic(a,c,d){
     // Evaluate 2 C_k at the unscaled integer coordinates.
     const p=a.t*c.t,M=a.t*a.t+c.t*c.t-d.t*d.t;
     let x=2n,y=M,z=0n;
     for(let k=0;k<=10;k++){
       let dot=0n;
       for(let j=0;j<sizes[k];j++)dot+=a.W[k][j]*c.W[k][j];
       z+=dot*x*n**BigInt(20-2*k);
       const t=M*y-p*p*x;x=y;y=t;
     }
     return z;
   }
   function side(a,exception){
     const K=2n*cyclic(a,star,star)+cyclic(star,star,a);
     const V=42n*K+a.f+2n*star.f;
     if(exception)requireOK(V%3n===0n,"exception");
     const h=U-(exception?V/3n:V);
     return [84n*a.q+h,84n*a.q+2n*h];
   }
   const S=side(star,true);
   const X=Array.from({length:2*D+1},(_,i)=>side(raw(BigInt(i),n),false));
   const E=X.slice(1).map((_,i)=>{
     const t=Math.floor(16*i/D);
     const curv=2*H[t][96]+H[96][96]+J[t];
     return up(BigInt(curv)*U,8n*b*n*n);
   });
   const small=(x,y)=>x<y?x:y;
   let one=U,two=U,seen=0;
   for(let i=0;i<2*D;i++)one=small(one,small(X[i][0],X[i+1][0])-E[i]);
   // Exact minimum of a linear function on a slab in a rectangle.
   // If y in [j,j+1], write its squared increment as
   // (2j+1)v - v(1-v), where v=y-j.
   function slab(p,q,x,y,a,c){
     if(x*q>y*p)return slab(q,p,y,x,a,c);
     const M=x<0n?p+(y<0n?q:0n):0n;
     const demand=small(c,M<a?a:M);
     requireOK(0n<=a&&a<=demand&&demand<=p+q,"slab");
     const j=small(demand,p);
     const N=x*j*q+y*(demand-j)*p;
     return N<0n?-up(-N,p*q):N/(p*q);
   }
   for(let i=0;i*i<=2*D*D;i++){
     // Enumerate every closed pair of squares meeting the circle.
     let l=0,h=2*D;
     while(l<h){const j=(l+h)>>1;if((i+1)**2+(j+1)**2<4*D*D)l=j+1;else h=j}
     for(let j=l;j<2*D&&i*i+j*j<=4*D*D;j++){
       const a=BigInt(4*D*D-i*i-j*j)*2n;
       const p=BigInt(2*i+1)*2n,r=BigInt(2*j+1)*2n;
       const z=slab(p,r,X[i+1][1]-X[i][1],X[j+1][1]-X[j][1],a,a+1n);
       two=small(two,X[i][1]+X[j][1]+z-2n*(E[i]+E[j]));seen++;
     }
   }
   let j=0;
   while((j+1)**2<=3*D*D)j++;
   const a=4n*BigInt(3*D*D-j*j),p=4n*BigInt(2*j+1),v=X[j+1][1]-X[j][1];
   const extra=v<0n?-up(-v*(a+1n),p):v*a/p;
   const special=S[1]+X[j][1]+extra-2n*E[j];
   const F=x=>String((10n**9n*x)/U);
   report("pairs denominator",D,"slabs",seen,"one, special, two, special in 10^-9",...[one,S[0],two,special].map(F));
   requireOK([one,S[0],two,special].every(x=>x>0n),"pair tests");
 }
 pairs(8192);
 function orders(){
   function gcd(x,y){return y?gcd(y,x%y):x<0n?-x:x}
   function rat(x,y){const z=gcd(x,y);return String(x/z)+"/"+String(y/z)}
   const z=raw(0n,16n),v=raw(-1n,16n);
   const diff=84n*sq(z.Y[0])-z.f;
   requireOK(diff>0n&&10000n*diff<84n*z.Z*z.Z,"origin");
   requireOK(507n*84n*v.Z*v.Z<1000n*v.f&&1000n*v.f<508n*84n*v.Z*v.Z,"special");
   report("A(0)-f(0)",rat(diff,84n*z.Z*z.Z),"f(*)",rat(v.f,84n*v.Z*v.Z));
   const U=(n,m)=>9n*n*(n-1n)-2n*(73n*m-305n*(n-2n));
   let e=1000000n,a=e;
   const low=(x,y)=>x<y?x:y;
   for(let n=3n;n<=86n;n++){
     const m=5n*n+38n,p=n*(n-1n)/2n;
     const base=9n*(20n*m-55n*n)-U(n,m);
     if(n<=78n){e=low(e,base);continue}
     a=low(a,base+126n*(n-7n));
     const V=beta*p+eta*m;
     const newBound=9n*((n-2n)*V-(86n-n)*5n*p*bd)-84n*bd*U(n,m);
     const author=9n*(V-(86n-n)*(5500n*m+10n*(p-m)))-bd*U(n,m);
     requireOK(newBound>0n&&author>0n&&eta>(86n-n)*5490n,"order bound");
     report("n",String(n),"A+q method",rat(newBound,9n*84n*bd),"origin method",rat(author,9n*bd));
     if(n===86n)requireOK(15000n*author===14137n*9n*bd,"margin");
   }
   report("elementary margins",rat(e,9n),rat(a,9n));
   requireOK(e===504n&&a===2922n,"elementary");
   const N=9n*(3655n*beta+467n*eta)-bd*(9n*7310n-4n*(37n*467n-155n*84n));
   requireOK(N<0n,"negative control");report("at 467, journal",rat(N,9n*bd));
 }
 orders();
 report("PASS");
}
if(typeof module!=="undefined"&&require.main===module){
 const fs=require("fs"),path=require("path"),hash=require("crypto").createHash("sha256");
 const file=process.argv[2]||path.join(__dirname,"../../lower/eighty-six/five/after466/eightyseven/witness.txt");
 const source=fs.readFileSync(file,"utf8").replace(/\r\n/g,"\n");
 if(hash.update(source).digest("hex")!=="58d08a73215461c86e35fbc51704297349df007e3702f9654f08b6157b2c1bea")
   throw new Error("witness digest");
 main(source,console.log);
}
