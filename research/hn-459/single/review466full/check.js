"use strict";
// Supplemental independent calculation. Input is the signed predecessor geometry.js.
// The predecessor supplies the geometry. This file changes the marking range only.
function requireTrue(x,why){if(!x)throw Error(why);}
function allMarkings(source){
 const start=source.indexOf("function main(){");
 requireTrue(start>=0,"missing entry point");
 const {allCases,geometry,arcControls}=new Function("console",source.slice(0,start)+
    "\nreturn {allCases,geometry,arcControls};")(console);
 arcControls();
 const types=[0,0,0],rows=[0,1,2,3,4].map(()=>[0,0,0,0]);
 const graphs=allCases();
 for(const g of graphs)types[g.H.n===8?g.f.length:2]++;
 requireTrue(types.join()==="4,36,2","active graphs");
 console.log("Shape and forced cases",types.join(","));
 console.log("candidate marked_pairs assignments boxes depth");
 graphs.forEach((g,i)=>{
   for(const b of g.marked){
     const [p,count,d]=geometry(g,b),r=rows[b.length];
     console.log([i,b.length?b.map(e=>e.join("-")).join(","):"-",p,count,d].join(" "));
     r[0]++;r[1]+=p;r[2]+=count;r[3]=Math.max(r[3],d);
   }
 });
 const ans=[0,0,0,0];
 const expected=[[4,516,9940,8],[46,2528,10134,17],[110,20916,43470,13],[105,75178,74140,8],[42,129434,73828,2]];
 rows.forEach((r,i)=>{
   requireTrue(r.join()===expected[i].join(),"B="+i);
   console.log("B",i,r.join(" "));
   for(let j=0;j<3;j++)ans[j]+=r[j];
   ans[3]=Math.max(ans[3],r[3]);
 });
 console.log("All markings",ans.join(" "));
 requireTrue(ans.join()==="307,228572,211512,17","totals");
}
function gcd(a,b){return b===0n?(a<0n?-a:a):gcd(b,a%b);}
function frac(x,y){const d=gcd(x,y);return x/d+"/"+y/d;}
function bounds(){
 // Work throughout on an integer lattice clearing all the denominators.
 const L=840000n*830000n*420000n*100000n*10000n*18n;
 function sc(a,b=1n){requireTrue(a*L%b===0n,"scale");return a*L/b;}
 const beta=sc(-1757n,500n), eta=sc(-346n,10000n), gamma=sc(1197n,100000n);
 const W=[sc(9326n,840000n),sc(9160n,840000n),sc(1217n,830000n),
   sc(6529n,420000n),sc(100n,830000n),sc(332n,420000n)];
 // For r=1 and s=0 the radial factor is 2 and all T_k arguments are 1.
 const atoms=[5000n,5000n,2500n,2500n,7500n,2500n];
 const H=W.reduce((s,x,i)=>s+x*atoms[i],0n)/10000n;
 requireTrue(H===sc(20643n,1328000n),"unit endpoint");
 console.log("H(1,0)",frac(H,L));
 const tau=9893n;
 const Bsum=tau*(168n*(W[2]+W[4])+85n*(W[3]+W[5]))/20000n;
 const Asum=85n*tau*(W[0]+W[1])/10000n;
 const slope=gamma+2n*(W[0]*64690n+W[1]*159215n)/10000n;
 const intercept=eta+2n*(H-gamma-Asum)-Bsum;
 const D=n=>intercept+n*slope;
 const triple=(n,m)=>beta*(n*(n-1n)/2n)+m*D(n);
 const journal=(n,m)=>L*n*(n-1n)-sc(4n*(37n*m-155n*(n-2n)),9n);
 const conference=(n,m)=>L*n*(n-1n)-sc(2n*(73n*m-305n*(n-2n)),9n);
 const M=466n,expected=[
    ["42506/9","42628/9"],["44620/9","44732/9"],["15584/3","5206/1"]];
 const r=[84n,85n];
 requireTrue(D(84n)===sc(8759693446543n,232400000000n)&&D(85n)===sc(3804238486867n,99600000000n),"linear coefficient");
 requireTrue(triple(84n,M)===sc(617581348244519n,116200000000n)&&triple(85n,M)===sc(261647563440011n,49800000000n),"distance lower bound");
 for(const n of [83n,...r]){
   const j=journal(n,M),c=conference(n,M);
   requireTrue([frac(j,L),frac(c,L)].join()===expected[Number(n)-83].join(),"crossings");
   console.log("order",n.toString(),"journal",frac(j,L),"conference",frac(c,L));
   if(n===83n){
     requireTrue(22n*M-66n*n===4774n&&c<4774n*L&&j<4774n*L,"degree lower bound");
     continue;
   }
   const far=20n*M-55n*n+12n*(n-6n);
   requireTrue(far>=5593n&&c<=5206n*L&&j<=5206n*L,"far pairs");
   requireTrue(D(n)>0n&&triple(n,M)>5206n*L,"diameter at most six");
   console.log("D",frac(D(n),L),"distance lower",frac(triple(n,M),L),"far",far.toString());
 }
 // Hinge of the two estimates. The argument for 465 does not work with both weaker inequalities.
 requireTrue(triple(85n,465n)<conference(85n,465n),"conference control");
 const score=m=>m*sc(10270161n,1000000000n)+sc(1779531n*250786n,1000000000n*2000n);
 requireTrue(score(465n)===sc(4998765595683n,1000000000000n)&&score(465n)<5n*L&&score(466n)>5n*L,"mean score");
 console.log("mean at 465",frac(score(465n),L));
 console.log("control at 466",frac(score(466n),L));
 console.log("PASS");
}
function check(source){allMarkings(source);bounds();}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
 const source=fs.readFileSync(path.resolve(__dirname,"../review86/geometry.js"));
 const digest=crypto.createHash("sha256").update(source).digest("hex");
 requireTrue(digest==="463f2c1ffe57b80d5234c57b16b453b84fd0c2a2442ba7690acc68f35f0a0f79","predecessor digest");
 check(source.toString("utf8"));
}
