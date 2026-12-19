// The matrix and permutation checks in Boundary.md, for p=5.
import assert from "node:assert/strict";
const p=5;
const range=n=>Array.from({length:n},(_,i)=>i);
const sym=s=>Array.from(s).sort((x,y)=>x-y).join();
const det=(u,v)=>((u%5)*Math.floor(v/5)-(v%5)*Math.floor(u/5)+25)%5;
const plus=(x,y)=>(x%5+y%5)%5+5*((Math.floor(x/5)+Math.floor(y/5))%5);
const jmul=(x,y)=>plus(x%25,y%25)+25*((Math.floor(x/25)+Math.floor(y/25)+det(x%25,y%25))%5);
const pairs=[];
for(let a=0;a<25;a++)for(let b=0;b<25;b++)if(det(a,b)===1)pairs.push([a,b]);
assert.equal(pairs.length,120);
assert.deepEqual(pairs[0],[1,5]);
const action=(g,v)=>{
  const [a,b]=pairs[g],x=v%5,y=Math.floor(v/5)%5;
  return ((a%5)*x+(b%5)*y)%5+5*((Math.floor(a/5)*x+Math.floor(b/5)*y)%5)+25*Math.floor(v/25);
};
const mul=pairs.map((_,g)=>pairs.map(([x,y])=>{
  const a=action(g,x),b=action(g,y);
  return pairs.findIndex(([u,v])=>u===a&&v===b);
}));
for(const r of mul){assert.equal(new Set(r).size,120);assert(!r.includes(-1))}
const A=range(120),V=range(125);
for(const g of A)for(const x of V)for(const y of V){
  assert.equal(action(g,jmul(x,y)),jmul(action(g,x),action(g,y)));
}
// Affine transformations are uniquely determined by their values on the
// identity and the two given noncentral generators of J.
const affine=new Set();
for(const x of V)for(const g of A)affine.add([x,jmul(x,action(g,1)),jmul(x,action(g,5))].join());
assert.equal(affine.size,15000);
function generated(xs,tab){
  const R=new Set([0]);
  for(const g of R)for(const x of xs)R.add(tab[g][x]);
  return R;
}
function lines(){
  const found=new Map();
  for(let v=1;v<25;v++){
    const L=range(25).filter(x=>det(v,x)===0);
    found.set(L.join(),L);
  }
  return [...found.values()];
}
const L=lines();
assert.equal(L.length,6);
let planeChecks=0;
for(const line of L){
  const v=line[1];
  const U=A.filter(g=>action(g,v)===v);
  const B=A.filter(g=>line.includes(action(g,v)));
  assert.equal(U.length,5);assert.equal(B.length,20);
  for(const g of A)if(!B.includes(g))assert.equal(generated([...U,g],mul).size,120);
  const plane=V.filter(x=>line.includes(x%25));
  assert.equal(plane.length,25);
  for(const g of A)for(const w of V){
    const fixed=plane.every(x=>jmul(w,action(g,x))===jmul(x,w));
    assert.equal(fixed,U.includes(g)&&plane.includes(w));
    planeChecks++;
  }
}
console.log("SL2(5) automorphisms",A.length,"affine maps",affine.size,
  "line-plane centralizer tests",planeChecks);
const scalar=pairs.findIndex(([a,b])=>a===4&&b===20);
const representatives=A.filter(i=>i<mul[i][scalar]);
assert.equal(representatives.length,60);
const image=A.map(i=>representatives.indexOf(Math.min(i,mul[i][scalar])));
const tab=representatives.map(i=>representatives.map(j=>image[mul[i][j]]));
const all=range(60), inv=tab.map(row=>row.indexOf(0));
const groups=[new Set([0])], seen=new Set(["0"]);
for(const T of groups)for(const g of all)if(!T.has(g)){
  const R=generated([...T,g],tab),s=sym(R);
  if(!seen.has(s)){groups.push(R);seen.add(s)}
}
assert.equal(groups.length,59);
function solvable(T){
  let old=T;
  while(old.size>1){
    const c=new Set();
    for(const x of old)for(const y of old)c.add(tab[tab[x][y]][tab[inv[x]][inv[y]]]);
    const D=generated([...c],tab);
    if(D.size===old.size)return false;
    old=D;
  }
  return true;
}
for(const T of groups)assert.equal(solvable(T),T.size<60);
const conjugate=(T,g)=>sym([...T].map(x=>tab[tab[inv[g]][x]][g]));
const normal=groups.filter(T=>all.every(g=>conjugate(T,g)===sym(T)));
assert.deepEqual(normal.map(T=>T.size),[1,60]);
const syl=groups.filter(T=>T.size===4);
assert.equal(syl.length,5);
const dirs=syl.map(sym);
const perm=all.map(g=>syl.map(T=>dirs.indexOf(conjugate(T,inv[g]))));
for(const u of perm){
  assert.equal(new Set(u).size,5);assert(!u.includes(-1));
  let sign=0;
  for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)if(u[i]>u[j])sign^=1;
  assert.equal(sign,0);
}
assert.equal(new Set(perm.map(v=>v.join())).size,60);
for(const i of all)for(const j of all)for(let k=0;k<5;k++)
  assert.equal(perm[tab[i][j]][k],perm[i][perm[j][k]]);
console.log("PSL2(5) subgroups",groups.length,"solvable proper",groups.length-1,
  "normal",normal.length,"distinct even permutations",perm.length);
