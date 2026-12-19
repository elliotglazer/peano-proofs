// Check the quaternion exclusion with only the bundled data and Node.js.
// Optional argument: the project's original catalogue/words.json.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {collapse} from "./relations.mjs";

const data=file=>JSON.parse(readFileSync(new URL(file,import.meta.url),"utf8"));
const rels=data("presentations.json").rows, certificates=data("eights.json");
if(process.argv[2]){
 const source=JSON.parse(readFileSync(process.argv[2],"utf8")).rows;
 assert.deepEqual(source.map(r=>r.name),Object.keys(rels));
 for(const r of source){
   const words=rels[r.name].map(w=>[...w].map(c=>2*(c.toLowerCase().charCodeAt(0)-97)+Number(c===c.toUpperCase())));
   assert.deepEqual(words,r.words);
   assert.equal(Math.max(...words.flat().map(i=>i>>1))+1,r.generators);
 }
 console.log("All 26 literal relator lists and generator counts agree with the supplied catalogue.");
}
const range=n=>Array.from({length:n},(_,i)=>i);

import {checkedTuple} from "./tuple.mjs";
function checkImage(name,cert){
 const {id,gens,mul,eq,product,pow,map,word,reverse}=checkedTuple(name,cert,rels);
 if(name==="M11"){
   const p=w=>[...w].map(v=>parseInt(v,16));
   const all=[id],keys=new Set([String(id)]);
   for(const x of all)for(const y of gens){
     const z=mul(x,y), k=String(z);
     if(!keys.has(k)){keys.add(k);all.push(z);assert(all.length<=7920);}
   }
   const a=p("3472586019a"), b=p("8345076129a"), z=mul(a,a);
   assert(keys.has(String(a))&&keys.has(String(b)));
   assert(!eq(z,id)&&eq(z,mul(b,b))&&eq(mul(z,z),id)&&eq(mul(a,b),product(b,a,z)));
   return "quaternion eight";
 }
 const [w,e,u,m,v,h,r]=cert.test;
 const t=pow(word(w),e);
 const partner=(s,k)=>{assert(/^[abc]+$/.test(s));return pow(product(t,word(reverse(s)),t,word(s)),k);};
 const x=partner(u,m),y=partner(v,h),z=pow(mul(x,y),r);
 let group=[id];
 for(const g of [t,x,z]){
   assert(eq(mul(g,g),id));
   assert(group.every(a=>eq(mul(g,a),mul(a,g))&&!eq(a,g)));
   group=group.concat(group.map(a=>mul(a,g)));
 }
 assert.equal(group.length,8);
 return "elementary abelian eight";
}
const done=new Set();
function mark(n){assert(Object.hasOwn(rels,n)&&!done.has(n));done.add(n);}
certificates.M11={perms:["3498705a162","758634921a0"].map(w=>[...w].map(x=>parseInt(x,16)))};
for(const [name,c] of Object.entries(certificates)){
 console.log(name,rels[name].length,"relators,",checkImage(name,c));
 mark(name);
}

let calls=0,labels=0,scans=0;
function verifyCollapse(n,extra){
 const ws=[...rels[n],...extra];
 // If x=1, (xy)^3=1 and y^2=1, then y=1. Either factor order in the word works.
 for(let j=0;j<ws.length;j++)if(/^[a-l]$/.test(ws[j])){
   const x=ws[j];
   for(const y of "abcdefghijkl")if(!ws.includes(y)&&ws.includes(y+y)&&
       (ws.includes((x+y).repeat(3))||ws.includes((y+x).repeat(3))))ws.push(y);
 }
 const proof=collapse(ws,140000);
 assert(proof,n+" did not collapse with "+extra.join(","));
 calls++;labels+=proof.labels;scans+=proof.steps;
 return proof.labels;
}
const triples={Suz:"ace",ONan:"ace",Co1:"acg",Co3:"ace",Fi23:"ace",Fi24Prime:"bdf",Th:"ace",B:"ace",M:"ace"};
for(const [n,trip] of Object.entries(triples)){
 const w=rels[n],more=[];
 if(n==="Th"){for(const s of ["hhCA","HAha"])assert(w.includes(s));more.push("acac");}
 for(const x of trip)assert(w.includes(x+x));
 for(const x of trip)for(const y of trip)if(x<y){
   assert([...w,...more].some(s=>s.toLowerCase()===(x+y).repeat(2)));
 }
 const sizes=range(7).map(i=>verifyCollapse(n,[...more,[...trip].filter((c,j)=>(i+1)&(1<<j)).join("")]));
 console.log(n,"independent triple",trip,"largest count",Math.max(...sizes));mark(n);
}
for(const [n,required,alternatives] of [
 ["Ru",["aaaa","bb","cc","CBABcbab"],["aa","c","cBAAb"]],
 ["HN",["aaaa","ccaa","ACac"],["aa","Ac","ac"]],
 ["Ly",["aaaaaaaa","ffAA","Fafaaa"],["aaaa"]],
]){
 for(const w of required)assert(rels[n].includes(w));
 console.log(n,"forced collapses",alternatives.map(s=>verifyCollapse(n,[s])).join(","));
 mark(n);
}
assert.equal(done.size,26);assert.equal(Object.keys(rels).length,26);
console.log("Coverage",done.size,"rows. Collapses",calls,"labels",labels,"relator scans",scans);
assert.equal(collapse(["aa","bbb","ababababab"],3000),null);
assert.equal(collapse(["aa","bb","abab"],300),null);
const bad=structuredClone(certificates.M12);
bad.perms[1]=bad.perms[0].slice();
assert.throws(()=>checkImage("M12",bad));
const broken=structuredClone(certificates.J4);
broken.test[1]=2;
assert.throws(()=>checkImage("J4",broken));
console.log("Negative controls passed: two nontrivial presentations, commuting image, dependent triple.");
