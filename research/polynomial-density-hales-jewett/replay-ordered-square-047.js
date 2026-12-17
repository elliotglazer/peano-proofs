function pilot(r, trials) {
const at=Array.from({length:r},()=>Array(r));let m=0;
for(let i=0;i<r;i++)for(let j=i;j<r;j++)at[i][j]=at[j][i]=m++;
const V=1<<m;
const mask=B=>{let s=0;for(const i of B)for(const j of B)s|=1<<at[i][j];return s;};
const cycles=[];
for(let a=0;a<r;a++)for(let b=0;b<r;b++)for(let c=0;c<r;c++)if(a!==b&&a!==c&&b!==c){
let S=mask([a,b,c]);let steps=[mask([a,b]),mask([a]),mask([a,c]),mask([b]),mask([c]),mask([b,c])];
let base=[0];for(let t of steps){let p=base.at(-1);if((p&t)!==0&&(p&t)!==t)throw Error('invalid');base.push(p^t);}if(base.at(-1)!==S||new Set(base).size!==7)throw Error('not closed');
for(let out=(V-1)^S;;out=(out-1)&((V-1)^S)){
cycles.push(base.map(p=>p|out));if(out===0)break;
}
}
let best=[];let order=Array.from(cycles.keys()),s=42;
for(let rep=0;rep<trials;rep++){
for(let i=order.length-1;i>0;i--){s^=s<<13;s^=s>>>17;s^=s<<5;let j=(s>>>0)%(i+1);[order[i],order[j]]=[order[j],order[i]];}
const used=new Uint8Array(V), chosen=[];
for(const i of order){const vs=cycles[i];if(vs.some(v=>used[v]))continue;for(const v of vs)used[v]=1;chosen.push(vs);}
if(chosen.length>best.length)best=chosen;
}return {r,m,V,nCandidates:cycles.length,count:best.length,bound:(V-best.length)/(2*V),best};
}
const p=pilot(5,25);
if(p.count!==1972)throw Error("unexpected candidate packing");
const bit=(a,b)=>{let [i,j]=a<=b?[a,b]:[b,a];return i*5-i*(i-1)/2+j-i;};
const masks=new Set(Array.from({length:31},(_,k)=>{
  const B=k+1;let m=0;
  for(let i=0;i<5;i++)for(let j=i;j<5;j++)
    if((B&(1<<i))&&(B&(1<<j)))m|=1<<bit(i,j);
  return m;
}));
const seen=new Set();
for(const C of p.best){
  if(C.length!==7)throw Error("cycle length");
  for(let i=0;i<7;i++){
    const a=C[i], b=C[(i+1)%7];
    if(!Number.isInteger(a)||a<0||a>=32768||seen.has(a)||
       !masks.has(a^b)||(a&b)!==Math.min(a,b))
      throw Error("illegal flip or repeated vertex");
    seen.add(a);
  }
}
const choose=(n,k)=>{
  if(k<0||k>n)return 0n;
  let r=1n;for(let t=1;t<=k;t++)r=r*BigInt(n+1-t)/BigInt(t);
  return r;
};
let den=0n;
for(let j=0;j<=5;j++)den+=choose(5,j)*choose(37,5-j)*(1n<<BigInt(j*(j-1)/2));
const bad=den-choose(42,5);
if(den!==987666n||bad!==136998n)throw Error("second moment");
const c=BigInt(p.count);
if(100n*((32768n-c)*den**3n+c*bad**3n)>=47n*65536n*den**3n)
  throw Error("density comparison");
console.log(p.count,seen.size,"0.47 bound verified at N=127");