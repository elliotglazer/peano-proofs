"use strict";
// Independent arithmetic checks for congruences.tex. BigInt for ring arithmetic.
function ok(g,s){if(!g)throw Error(s);}
const mod=(a,m)=>((a%m)+m)%m,zero=[0n,0n,0n,0n],one=[1n,0n,0n,0n];
function plus(x,y){return x.map((a,i)=>a+y[i]);}
function scale(c,x){return x.map(a=>c*a);}
function prod(x,y){
 const r=Array(7).fill(0n);
 for(let i=0;i<4;i++)for(let j=0;j<4;j++)r[i+j]+=x[i]*y[j];
 for(let j=6;j>=4;j--){r[j-1]+=955n*r[j];r[j-4]+=37n*r[j];}
 return r.slice(0,4);
}
const basis=zero.map((_,j)=>zero.map((_,i)=>i===j?1n:0n));
function eq(x,y,m=0n){return x.every((a,i)=>m?mod(a-y[i],m)===0n:a===y[i]);}
function red(x,m){return x.map(a=>mod(a,m));}
function det(rows){
 if(!rows.length)return 1n;
 return rows[0].reduce((t,a,j)=>t+(j%2===0?a:-a)*det(rows.slice(1).map(r=>r.filter((_,i)=>i!==j))),0n);
}
function eg(x,m){
 if(!m)return [x,1n,0n];
 const [d,a,b]=eg(m,x%m);return [d,b,a-(x/m)*b];
}
function inv(x,m){
 const R=basis.map(y=>prod(x,y));
 const n=det(R),[d,g]=eg(mod(n,m),m);
 if(d!==1n)return null;
 const y=red(basis.map((_,j)=>g*det(R.map((r,i)=>i===j?one:r))),m);
 ok(eq(prod(x,y),one,m),"inverse");return y;
}
function poly(t){return t**4n-955n*t**3n-37n;}
ok(poly(955n)<0n&&poly(956n)>0n&&111n<918n**4n,"root");
ok(955%37!==0&&148%37===0&&37*955**2%37**2!==0,"resolvent");
for(const p of [2,3,5,7,11,13]){
 for(let i=0;i<p;i++)ok(poly(BigInt(i))%BigInt(p)!==0n,"linear factor");
 if(p<=5)for(let a=0;a<p;a++)for(let b=0;b<p;b++){
  const q=[-37,0,0,-955,1];
  for(let i=4;i>=2;i--){q[i-1]-=q[i]*a;q[i-2]-=q[i]*b;}
  ok(q[0]%p!==0||q[1]%p!==0,"quadratic factor");
 }
}
console.log("quartic factors at 2,3,5,7,11,13 and quadratic-subfield test passed");
const U=[];
for(let k=0;k<625;k++){
 const w=zero.map((_,j)=>Math.floor(k/5**j)%5),[a,b,c,d]=w;
 if((a*a+c*c+2*(b*b+d*d))%5===1&&(a*b+c*d)%5===0)U.push(w.map(BigInt));
}
ok(U.length===24,"order");
const colors=[0,0,0,0,0];
for(const s of U)colors[Number((s[0]+s[1]+s[2])%5n)]++;
ok(colors.join()==="0,6,6,6,6","coloring");
console.log("base step label frequencies "+colors);
let sets=0;
for(let M=1;M<=180;M++){
 let P=5;while(P<M)P*=5;
 const Ls=[];
 for(let d=1;d<=M;d++)if(d%5){
   let m=5*d;while(m*5<=M)m*=5;
   const L=P*d,B=1n+65536n*BigInt(M)**4n*BigInt(m);
   ok(m<=5*M&&L<=5*M*M&&L%m===0,"modulus");
   ok(B>3n*BigInt(4*m)**3n&&B>100n*BigInt(M)**4n&&B%BigInt(m)===1n,"spacing");
   for(let e=d;e<=M;e*=5)ok(m%e===0,"coverage");
   for(const R of Ls)ok(Math.abs(L-R)*(5*M*M)**2>=L*R,"rays");
   Ls.push(L);sets++;
 }
}
console.log("checked "+sets+" modulus choices and separations");
ok(20n*956n**3n<2n**35n&&401n<2n**9n&&2n**35n+16n*2n**9n+1n<2n**36n,"integers");
ok(22*2**18>375*15000&&120<11**2&&5*24*15===450*4&&25*450+24===11274&&11274<2**18,"stability");
let lifts=0,maxbit=0;
for(let M of [1n,5n,7n,12n,25n,101n,625n,7919n]){
 let P=5n;while(P<M)P*=5n;
 for(let d of [1n,2n,3n,4n,7n,9n,11n,13n,14n,21n,37n,49n,77n,169n,1728n,2401n]){
  if(d>M)continue;
  let m=5n*d;while(m*5n<=M)m*=5n;
  const L=P*d,B=1n+65536n*M**4n*m;
  for(let h=0;h<U.length;h++){
   // Choose a class reducing to dU mod 5 and to 1 mod d.
   const s=red(U[h].map((x,j)=>one[j]+d*mod(x-one[j]*eg(d,5n)[1],5n)+5n*d*BigInt(h*7+j)),m);
   ok(eq(s,scale(d,U[h]),5n)&&(d===1n||eq(s,one,d)),"CRT");
   const u=inv(s,m);ok(u!==null,"CRT unit");
   const xi=red(scale(-1n,plus(one,u)),m);
   const Q=BigInt(17+h),N=1n+16n*L*m*Q,j=BigInt(h-13)*N,t=plus(xi,scale(m*j,one));
   const D=plus(plus(scale(N*N,one),scale(N,t)),scale(L*L,prod(t,t)));
   const X=scale(-1n,plus(scale(N*N,one),scale(2n*L*L*N,t)));
   const Y=plus(scale(N*N,one),scale(-L*L,prod(t,t)));
   ok(eq(plus(plus(prod(X,X),prod(X,Y)),scale(L*L,prod(Y,Y))),scale(L*L,prod(D,D))),"exact conic");
   const iD=inv(D,m);ok(iD!==null,"lift denominator");
   ok(eq(prod(X,iD),s,m)&&eq(prod(Y,iD),scale(-1n,s),m),"lift residue");
   ok(eq(prod(plus(scale(2n,X),Y),iD),scale(d,U[h]),5n),"physical invariant");
   const r=red(zero.map((_,i)=>BigInt(31*h*(i+1))+m-1n),m),rp=red(plus(r,s),m);
   const delta=prod(scale(B,plus(r,scale(-1n,rp))),D);
   ok(eq(plus(X,delta),zero,m)&&eq(Y,delta,m),"anchor comparison");
   maxbit=Math.max(maxbit,...D.concat(X,Y).map(x=>x.toString(2).replace("-","").length));lifts++;
  }
 }
}
console.log("exact rational lifts in the quartic order "+lifts+" largest numerator or denominator coefficient bits "+maxbit);
