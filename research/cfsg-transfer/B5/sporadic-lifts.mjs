// Second application of the finite tuples: central extensions.
// This replay includes the base sporadic tests, in particular M11 and the J1 eight.
import "./sporadic.mjs";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {checkedTuple} from "./tuple.mjs";
import {collapse} from "./relations.mjs";
const read=file=>JSON.parse(readFileSync(new URL(file,import.meta.url),"utf8"));
const R=read("presentations.json").rows, C={...read("eights.json"),...read("more-images.json")};
const L=read("lift.json");
const done=new Set(["M11"]); // quaternion subgroup already checked
for(const [name,cert] of Object.entries(L)){
 const {id,mul,eq,product,pow,word,reverse}=checkedTuple(name,C[name],R);
 const [w,d,u,k,v,l,m,h,s,t]=cert;
 const a=pow(word(w),d);
 const invol=x=>!eq(x,id)&&eq(mul(x,x),id);
 assert(invol(a));
 const conjugate=w=>{assert(/^[a-g]+$/.test(w));return product(word(reverse(w)),a,word(w));};
 function elt(w,k){
   if(w==="")return id;
   const D=mul(a,conjugate(w));
   assert(eq(pow(D,k),id));
   if(k===1)return word(w);
   return k%2?mul(word(w),pow(D,(k-1)/2)):pow(D,k/2);
 }
 const X=mul(elt(u,k),elt(v,l));
 assert(eq(mul(X,a),mul(a,X))&&m%2===0);
 const y=pow(X,m),b=conjugate(h);
 assert(invol(y)&&!eq(y,a)&&invol(b));
 assert(s%2===1&&t%2===1&&eq(pow(mul(b,a),s),id)&&eq(pow(mul(b,y),t),id));
 console.log(name,"distinct conjugate involutions, second a square in the first centralizer");
 done.add(name);
}
{
 const {id,eq,word,pow,product,mul,reverse}=checkedTuple("J1",C.J1,R);
 const [w,k,u,m,v,h,r]=C.J1.test;
 const t=pow(word(w),k),e=(s,z)=>pow(product(t,word(reverse(s)),t,word(s)),z);
 const x=e(u,m),z=pow(mul(x,e(v,h)),r);
 const bridge=product(word("B"),t,word("b"));
 const eight=[t,x,mul(t,x),z,mul(t,z),mul(x,z),product(t,x,z)];
 for(const y of eight){
   const g=mul(y,bridge);
   assert(Array.from({length:32},(_,i)=>2*i+1).some(i=>eq(pow(g,i),id)));
 }
 console.log("J1 seven involutions conjugate via one bridge");done.add("J1");
}
{
 // Consequences inside the subgroup on a,b,c,d,e.
 const words=R.Co3.filter(w=>/^[a-eA-E]+$/.test(w));
 const i="bdced",j="bcbdc",z="bdcbcd";
 const proof=collapse(words,20000,100000,[z+z,i+i+z,j+j+z,i+j+i+j+z]);
 assert(proof);
 const nontrivial=collapse([...R.Co3,z],25000);
 assert(nontrivial);
 console.log("Co3 quaternion relations and nontriviality",proof.labels,nontrivial.labels);
 done.add("Co3");
}
function nonscalar(n,w){
 const proof=collapse([...R[n],w],140000);
 assert(proof,n+" "+w+" collapse failed");
 return proof.labels;
}
for(const [n,w] of [["Suz","ac"],["Co1","de"],["Th","ac"],["Ly","aaaa"]]){
 console.log(n,"nonidentity",w,"labels",nonscalar(n,w));done.add(n);
}
for(const [n,w] of [["Fi23","aceg"],["Fi24Prime","bdfg"],["B","aceg"],["M","aceg"]]){
 const r=R[n].map(x=>x.toLowerCase());
 const letters=[..."abcdefghijkl"].filter(x=>r.includes(x+x));
 const edge=(a,b,m)=>r.includes((a+b).repeat(m))||r.includes((b+a).repeat(m));
 const odd=(a,b)=>edge(a,b,3)||edge(a,b,5);
 const comm=(a,b)=>a!==b&&edge(a,b,2);
 const reached=new Set([w[0]]);
 for(const a of reached)for(const c of letters)if(odd(a,c))reached.add(c);
 assert([...w].every(a=>letters.includes(a)&&reached.has(a)));
 const pair=(a,b)=>[a,b].sort().join("");
 const pairs=new Set([pair(w[0],w[1])]);
 for(const [a,b] of pairs)for(const c of letters){
   if(odd(a,c)&&comm(b,c))pairs.add(pair(b,c));
   if(odd(b,c)&&comm(a,c))pairs.add(pair(a,c));
 }
 for(const a of w)for(const b of w)if(a<b)assert(comm(a,b)&&pairs.has(pair(a,b)));
 console.log(n,"four conjugate commuting labels, conjugate pairs",w,"labels",nonscalar(n,w));
 done.add(n);
}
assert.equal(done.size,26);assert(Object.keys(R).every(n=>done.has(n)));
console.log("All 26 presentation rows covered for the noncentral involution test.");
