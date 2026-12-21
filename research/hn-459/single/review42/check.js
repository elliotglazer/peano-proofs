"use strict";
// Independent checks of the numerical estimates in the revised upper bound.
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
 const k=6144n,d=k*(k+1n)/2n,l=65n*k/64n,s=k*l,w=k+s,nu=q(1,two(100)),rho=q(1,two(40));
 ck(w===38344704n&&d===18877440n&&l===6240n,"moment");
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
 ck(6n*k*51n<two(22)&&100n*two(13)>60n*k&&384n*k*k+54n*k*k<two(35),"prime costs");
 let E=q(1),term=q(1);for(let i=1;i<=24;i++){term=term.div(i);E=E.add(term);}
 const Eh=E.add(term.div(25).mul(q(26,25)));
 ck(q(271,100).lt(E)&&Eh.pow(20).lt(two(29))&&Eh.pow(39).lt(866n*10n**14n),"natural base");
 ck(q(271*39*4096*3,400).pow(200).n>q(271*39*4096*3,400).pow(200).d*two(3661),"line gross");
 const mg=q(753,1000).mul(two(13)).mul(q(25,16n*5n**32n)).mul(866n*10n**14n).mul(q(29,20));
 ck(mg.lt(q(52,1000))&&q(31).lt(q(16,100).sub(mg).mul(341))&&q(39*29,40).lt(29),"line net");
 ck(3n*(4n*5n**31n*two(14)+1n)<two(91)&&2*91*4<244*3,"differences");
 const kmin=two(21);
 ck(488n*kmin/two(13)+30n+42n<kmin,"determinant");
 const om=q(1,25000),delta=q(199,1000),e=259025n,m=max(kmin,3n*e+1184n),h=BigInt((m-1n).toString(2).length);
 const J=127n*two(35)+two(33)*(h-21n),y=J+1400n*m+4n;
 ck(m===two(21)&&h===21n&&J===4363686772736n&&y===4366622785540n&&y<two(42)&&2n*y+2n<two(43),"exponent");
 ck(5n**16n>two(32)&&5n**16n<two(38)&&38n*two(14)+4n<two(20)&&20n*two(14)<two(19),"support");
 ck(38n*two(14)+20n*(89n*two(14)+1n)<two(26)&&20n*m*(89n+180n*m)<two(500),"lists");
 ck(4n*two(35)<=256n*two(29)&&2n*k*k<two(27)&&4n*k<two(16),"small count");
 ck(201n**100n<2n*200n**100n&&om.div(100000).lt(q(1,200n*two(19))),"rounding");
 ck(q(3645*4,300).lt(50)&&q(1).lt(q(3*341,100)),"scalar threshold");
 const large=q(1458,10).mul(w).add(two(9)+6n*two(22)+two(20)).div(two(30));
 const small=488n+4n*two(22)+2n*(204n*two(14)+52n)+5n;
 ck(small<two(26)&&small+6n*two(26)<two(30)&&large.lt(q(524,100)),"transition counts");
 const rootcost=q(2n*(1n+k*(38n*two(14)+4n)+two(21)),two(30));
 ck(rootcost.lt(q(713,100)),"root");
 const c=q(363,10),v=q(1,288000);
 ck(288000n**200n<two(3629)&&q(3629,100).lt(c.mul(q(1).sub(v))),"envelope");
 const tail=c.mul(q(999,1000).sub(v.div(om))).sub(q(145,100n*two(27)*341n).div(om));
 ck(q(27).lt(q(8*341,100))&&q(33).lt(tail),"moment tail");
 const T=om.mul(J).mul(33).div(two(30));
 ck(q(715,100).lt(T.mul(q(1333,1000)))&&q(536,100).lt(T),"tail exponents");
 ck(q(1,64).lt(q(715-713,100))&&q(1,64).lt(q(536,100).sub(q(524*101,10000))),"excess");
 ck(q(1).lt(T.sub(q(2n*(two(29)+two(30)+two(22)*h),two(30))))&&q(two(23)).lt(om.mul(33n*two(33))),"small slope");
 ck(8n*two(11)*k*k<two(64)&&two(24)*256n>64n,"union");
 console.log("moment "+w+" inverse charge "+charge+" line charge "+mg);
 console.log("large "+large+" root "+rootcost+" tail "+tail+" rate "+T);
 const a=896n,b=5248n,n=two(28),t=q(15,1000),u=q(81,1000),alpha=q(66,100),cap=q(331,1000000);
 ck(a+b===k&&n>=2n*b*(b-1n),"windows");
 const p0=q(1).sub(u);
 function cost(p,wt=alpha) {
   const bonus=p0.lt(p)?p.sub(p0).pow(2):q(0);
   return t.mul(u.pow(2).div(wt).add(u.pow(2)).sub(bonus).add(p.mul(wt).add(1).sub(p).div(a)))
     .add(p.mul(wt).pow(2).add(q(1).sub(p).pow(2)).div(b-1n));
 }
 const A=alpha.pow(2).add(1).div(b-1n).sub(t);
 const D=t.mul(p0.mul(2).add(alpha.sub(1).div(a))).sub(q(2,b-1n));
 const crit=D.div(A.mul(-2));
 ck(A.lt(0)&&crit.eq(q(6389820607,6923338240))&&p0.lt(crit)&&crit.lt(1),"critical point");
 for(const x of [q(1,2),p0,crit,q(1)])ck(cost(x).lt(cap),"cost at "+x);
 ck(cap.lt(cost(crit,q(1))),"unit-weight control");
 const gain=dt=>q(a,n*(a-1n)).mul(t.mul(u).mul(2n*n).mul(dt).sub(cap.mul(n+2n*a))).sub(t.pow(2).div(2));
 ck(om.lt(gain(delta))&&gain(q(197,1000)).lt(om),"gain");
 console.log("critical "+crit+" cost "+cost(crit)+" weighted gain "+gain(delta));
 const tau=q(1999,10000),inv=q(1).div(tau),kap=q(1).sub(tau.mul(5)),ik=q(1).div(kap);
 ck(kap.eq(q(1,2000))&&ik.pow(2).add(ik).eq(4002000)&&ik.pow(2).add(inv.mul(ik)).lt(4020000),"Lipschitz");
 ck(7n*4002000n<28100000n&&(72000000n-7n)**2n>5n*(4020000n+28100000n)**2n,"products");
 const err=q(300*38,two(39)).add(q(1024*38,two(64)));
 const drift=q(38,two(54)).add(q(72000000*16).mul(q(1,two(47)).add(q(1,two(320)))));
 ck(inv.add(err).lt(q(5003,1000))&&err.lt(q(9,10000))&&drift.lt(q(1,10000))&&38*5003<256000,"norm");
 ck(delta.add(q(1,two(13))).lt(q(1992,10000)),"arc");
 const gap=q(999,1000).sub(q(5003*1992,10000000));
 ck(q(2,1000).lt(gap)&&q(1,two(20)).lt(q(2,49000*38)),"comparison");
 console.log("projected norm < 5003/1000 drift < 1/10000 gap "+gap);
 console.log("J "+J+" exponent "+y+" headroom "+(two(42)-y));
}
upper();

// Direct aligned blocks at each scale, including all ancestor offsets.
let blocks=0;
for(let d=0;d<=12;d++){
 const M=2**d;
 const e=Array.from({length:M},(_,i)=>{
  let a=0;for(let j=0;j<d;j++)a+=16*2**j*(2*((i>>j)&1)-1);
  ck(a===32*i-16*(M-1),"digit identity");return a;
 });
 for(let v=1;v<=M;v*=2)for(let l=0;l<M;l+=v){
  const c=(e[l]+e[l+v-1])/2;
  ck(Math.abs(c)+16*v<=16*M,"aligned denominator");
  for(let i=0;i<v;i++)ck(e[l+i]===c+32*i-16*(v-1),"rotation");
  blocks++;
 }
}
console.log("checked "+blocks+" aligned intervals");
// Enumerate all 3^7 patterns of absence and two possible classes per parity.
// Use complex unit scalars (1,i,-1,-i), reversing tie priority with the interval.
// Each entry of P is the sum of weights in units of 1/100.
// Multiplying pair expressions by 4a removes the triangular kernel.
// 60 is divisible by each positive multiplicity 2(a-l) that occurs below.
let count=0,mixed=0;
for(const a of [2,3,4])for(let code=0;code<3**7;code++){
 const state=Array.from({length:7},(_,i)=>Math.floor(code/3**i)%3);
 const re=[1,0,-1,0,0,-1,1],im=[0,1,0,-1,1,0,0];
 const P=Array(49).fill(0),N=Array(49).fill(0);
 let C=0,D=0,E=0,cover=0;
 for(let h=1-2*a;h<=7;h++)for(let parity=0;parity<2;parity++){
   const groups=[[],[]];
   for(let i=parity;i<7;i+=2)if(state[i]&&i>=h&&i<h+2*a)groups[state[i]-1].push(i);
   const [r,s]=groups.map(g=>g.length);
   const first=r===s?(h&1):Number(s>r);
   for(let f=0;f<2;f++){
     const g=groups[f],w=f===first?66:100;
     const x=g.reduce((v,i)=>v+re[i],0),y=g.reduce((v,i)=>v+im[i],0);
     C+=w*(x*x+y*y-g.length);D+=w*w*g.length*(g.length-1);
     E+=x;cover+=g.length;
     for(const i of g)for(const j of g)if(i<j){P[7*i+j]+=w;N[7*i+j]++;}
   }
 }
 let sum=0,second=0;
 for(let i=0;i<7;i++)for(let j=i+2;j<7;j+=2){
   const z=7*i+j,M=N[z],w=P[z];
   const valid=state[i]!==0&&state[i]===state[j]&&j-i<2*a;
   ck(M===(valid?2*a-(j-i):0),"multiplicity");
   if(M){sum+=2*w*(re[i]*re[j]+im[i]*im[j]);second+=2*w*w*(60/M);
     if(w!==66*M&&w!==100*M)mixed++;}
 }
 ck(sum===C&&second<=60*D,"pair sums");
 ck(cover===2*a*state.filter(Boolean).length&&E===2*a*re.reduce((v,x,i)=>v+(state[i]?x:0),0),"window cover");
 count++;
}
ck(mixed>0,"Jensen variation");
console.log("checked "+count+" complex window patterns with "+mixed+" mixed weights");
