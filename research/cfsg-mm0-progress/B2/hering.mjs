// Run with Node.js. Binary vectors are masks, matrices are lists of column masks.
import assert from "node:assert/strict";
const range = n => Array.from({length:n}, (_,i)=>i);
const points = range(8).slice(1);
const parity = x => ((x&1)^((x>>1)&1)^((x>>2)&1));
const dot = (a,b)=>parity(a&b);
const act=(g,v)=>g.reduce((r,x,i)=>r^((v>>i)&1 ? x : 0),0);
const mul=(f,g)=>g.map(v=>act(f,v));
const id=[1,2,4];
const code=g=>g[0]+8*g[1]+64*g[2];
const equal=(f,g)=>code(f)===code(g);
const mats=range(512).map(x=>[x&7,(x>>3)&7,(x>>6)&7]);
const J=mats.filter(g=>points.every(v=>act(g,v)!==0));
const inv=g=>J.find(h=>equal(mul(g,h),id));
const D=J.filter(g=>g[0]===1 && g[1]<4);
assert.equal(J.length,168);assert.equal(D.length,8);
function rank(xs) {
  const pivots=new Map();
  for(let x of xs){
    while(x) {
      const bit=x&-x;
      if(!pivots.has(bit)){pivots.set(bit,x);break;}
      x^=pivots.get(bit);
    }
  }
  return pivots.size;
}
const flags=points.flatMap(p=>points.filter(h=>!dot(p,h)).map(h=>[p,h]));
assert.equal(flags.length,21);
const mask=pred=>flags.reduce((m,f,i)=>pred(f)?m|1<<i:m,0);
const opposite=([a,b])=>mask(([p,h])=>dot(a,h)&&dot(p,b));
const incidence=points.flatMap(v=>[mask(([p,h])=>v===p),mask(([p,h])=>v===h)]);
assert.equal(rank(incidence),13);
const table=J.map(g=>flags.map(([p,h])=>{
  const i=flags.findIndex(([x,y])=>act(g,p)===x&&points.every(v=>dot(v,h)===dot(act(g,v),y)));
  assert.ok(i>=0);
  return i;
}));
const flag0=flags.findIndex(([p,h])=>p===1&&h===4);
const stabilizer=table.filter(f=>f[flag0]===flag0);
assert.equal(stabilizer.length,8);
const fixedEquations=stabilizer.flatMap(f=>f.map((v,i)=>(1<<v)^(1<<i)));
assert.equal(rank([...incidence,...fixedEquations]),20);
const opps=flags.map(opposite);
assert.equal(rank(opps),8);
const wt=x=>{let k=0;for(;x;x&=x-1)k++;return k;};
for(const f of opps) {
  assert.equal(wt(f),8);
  for(const row of incidence)assert.equal(wt(row&f)%2,0);
}
const f0=opposite([1,4]), f1=opposite([4,1]);
assert.equal(wt(f0&f1),3);
const transversals=table.filter(f=>f[flags.findIndex(([p,h])=>p===4&&h===1)]===flags.findIndex(([p,h])=>p===4&&h===1));
assert.equal(rank(transversals.map(f=>opps[f[flag0]]&f1)),8);
const Dfixed=mats.filter(x=>D.every(d=>equal(mul(x,d),mul(d,x))));
assert.deepEqual(Dfixed.map(code).sort((a,b)=>a-b),[0,64,code(id),code(id)^64].sort((a,b)=>a-b));
for(const x of Dfixed)if(code(x)!==0&&code(x)!==code(id)){
  const orbit=J.map(g=>code(mul(mul(g,x),inv(g))));
  assert.ok(rank(orbit)>=8);
  assert.equal(rank(orbit),rank([...orbit,code([0,1,0])]));
}
let four=0,seven=0;
for(const g of J){
 let order=1,w=g;
 while(!equal(w,id)){order++;w=mul(w,g);}
 if(order===4){
   four++;
   assert.ok(points.some(v=>rank([v,act(g,v),act(mul(g,g),v)])===3));
 }
 if(order===7){
   seven++;
   assert.equal(points.filter(v=>act(g,v)===v).length,0);
   const tr=((g[0]&1)^((g[1]>>1)&1)^((g[2]>>2)&1));
   assert.notEqual(code(g)^(tr*code(id)),0);
 }
}
assert.equal(four,42);assert.equal(seven,48);
for(const m of range(6).map(x=>x+1)){
 const r=2**m;
 const A=([x,y,z])=>[z,(x-z+r)%r,(y+z)%r];
 const same=(u,v)=>u.every((x,i)=>x===v[i]);
 let fixed=0;
 for(let i=0;i<r**3;i++){
   const v=[i%r,Math.floor(i/r)%r,Math.floor(i/r/r)];
   assert.ok(same(v,A(A(A(A(v))))));
   if(same(v,A(v))){
     fixed++;
     assert.ok(same(v,[v[0],0,v[0]]));
     const root=[v[0],0,0];
     assert.ok(same(v,A(A(root)).map((x,j)=>(x+root[j])%r)));
   }
 }
 assert.equal(fixed,r);
}
console.log("Hering checks passed. GL3(2) order",J.length,"flags",flags.length,"kernel dimension",21-rank(incidence),"D-fixed dimension",21-rank([...incidence,...fixedEquations]));
console.log("Conjugation and cyclic-matrix checks passed. Elements of orders 4 and 7",four,seven,"residue exponents 1 through 6.");
