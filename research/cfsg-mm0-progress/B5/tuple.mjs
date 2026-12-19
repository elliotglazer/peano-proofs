import assert from "node:assert/strict";
const range=n=>Array.from({length:n},(_,i)=>i);
function representation(cert){
 if(cert.perms){
   const id=range(cert.perms[0].length);
   for(const p of cert.perms)assert.deepEqual([...p].sort((a,b)=>a-b),id);
   return {id,gens:cert.perms,mul:(a,b)=>b.map(x=>a[x])};
 }
 const {p,n,out}=cert;
 assert([2,3,5,7,11].includes(p)&&n>=1&&n<=154);
 const bits=Math.ceil(Math.log2(p));
 const gens=out.map(w=>{
   const src=Buffer.from(w,"base64");assert.equal(src.length,Math.ceil(n*n*bits/8));
   assert.equal(src.toString("base64"),w);
   const x=new Uint8Array(n*n);
   for(let h=0;h<8*src.length;h++)if(src[h>>3]&(1<<(h&7))){
     assert(h<bits*n*n);
     x[Math.floor(h/bits)]|=1<<(h%bits);
   }
   assert(x.every(v=>v<p));
   return x;
 });
 const id=new Uint8Array(n*n);
 for(let j=0;j<n;j++)id[j*(n+1)]=1;
 function mul(A,B){
   const C=new Uint8Array(n*n),v=new Uint32Array(n);
   for(let i=0;i<n;i++){
     v.fill(0);
     for(let k=0;k<n;k++){
       const z=A[n*i+k];
       if(z)for(let j=0;j<n;j++)v[j]+=z*B[n*k+j];
     }
     for(let j=0;j<n;j++)C[n*i+j]=v[j]%p;
   }
   return C;
 }
 return {id,gens,mul};
}
export function checkedTuple(name,cert,rels){
 const {id,gens,mul}=representation(cert);
 const eq=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
 const product=(...xs)=>xs.reduce(mul,id);
 const pow=(x,e)=>{assert(Number.isInteger(e)&&e>=1&&e<256);
   let r=id; for(;e;e>>=1,x=mul(x,x))if(e&1)r=mul(r,x);return r;};
 const map={};
 for(const [j,x] of gens.entries()){
   let y=id,k=0;
   while(!eq(mul(x,y),id)){y=mul(y,x);assert(++k<64);}
   assert(eq(mul(y,x),id));
   map["abcdefg"[j]]=x;map["ABCDEFG"[j]]=y;
 }
 const word=w=>[...w].reduce((a,c)=>{assert(Object.hasOwn(map,c));return mul(a,map[c]);},id);
 const reverse=w=>[...w].reverse().map(c=>c.toUpperCase()).join("");
 assert(!eq(mul(map.a,map.b),mul(map.b,map.a)));
 for(const r of rels[name])assert(eq(word(r),id),name+" relator "+r);

 return {id,gens,mul,eq,product,pow,map,word,reverse};
}
