/**
 * Finite checks of the strong-embedding reduction in an odd extension.
 * Run with node sections.mjs. No external packages or files required.
 */
import assert from 'node:assert/strict';

const range=n=>Array.from({length:n},(_,i)=>i);
const symbols=range(5);
function permutations(rest) {
  if (!rest.length) return [[]];
  return rest.flatMap(x=>permutations(rest.filter(y=>y!==x)).map(p=>[x,...p]));
}
function even(p) {
  let a=0;
  for(let j=0;j<p.length;j++) for(let i=0;i<j;i++) a^=+(p[i]>p[j]);
  return !a;
}
const alt=permutations(symbols).filter(even), mult=alt.map(g=>alt.map(h=>{
  const a=h.map(i=>g[i]);
  return alt.findIndex(b=>b.every((x,j)=>x===a[j]));
}));
assert.equal(alt.length,60);
assert.deepEqual(alt[0],symbols);
const inverse=mult.map(row=>row.indexOf(0));
function generated(gens,mul) {
  const reached=[0], seen=new Set(reached);
  for(let i=0;i<reached.length;i++) for(const g of gens) {
    const x=mul(reached[i],g);
    if(!seen.has(x)) {reached.push(x);seen.add(x);}
  }
  return reached;
}
// Direct finite verification that the simple section A5 has no proper normal
// subgroup containing a nonidentity element.
for(let h=1;h<60;h++) {
  const conjugates=alt.map((_,i)=>mult[mult[inverse[i]][h]][i]);
  assert.equal(generated(conjugates,(a,b)=>mult[a][b]).length,60);
}

// A = ((F3^4) ⋊ A5) × C3, with the sum-zero permutation module in F3^5.
const vectors=range(81).map(i=>{
  const v=range(4).map(j=>Math.floor(i/(3**j))%3);
  v.push((12-v.reduce((a,b)=>a+b,0))%3);
  return v;
});
const encode=v=>v[0]+3*v[1]+9*v[2]+27*v[3];
const sum=vectors.map(v=>vectors.map(w=>encode(v.map((x,i)=>(x+w[i])%3))));
const neg=vectors.map(v=>encode(v.map(x=>(3-x)%3)));
const action=inverse.map(i=>vectors.map(v=>encode(alt[i].map(j=>v[j]))));
const at=(i,v=0,c=0)=>i+60*(v+81*c);
const all=range(60*81*3);
const perm=all.map(x=>x%60), vec=all.map(x=>Math.floor(x/60)%81), last=all.map(x=>Math.floor(x/4860));
const mul=(x,y)=>at(mult[perm[x]][perm[y]],sum[vec[x]][action[perm[x]][vec[y]]],(last[x]+last[y])%3);
const inv=all.map(x=>at(inverse[perm[x]],action[inverse[perm[x]]][neg[vec[x]]],(3-last[x])%3));
const conj=(z,g)=>mul(mul(inv[g],z),g);
const commute=(x,y)=>mul(x,y)===mul(y,x);
const image=(x,i)=>alt[perm[x]][i];
const outside=x=>image(x,0)!==0;
const involution=x=>x!==0&&mul(x,x)===0;
const B=all.filter(x=>!outside(x)), I=all.filter(involution), IB=B.filter(involution);
const t=I.find(outside), z=IB[0];
for(const g of all) assert.equal(mul(g,inv[g]),0);
for(const x of I) assert.equal(symbols.filter(i=>image(x,i)===i).length,1);
for(const i of symbols.slice(1)) {
  assert.ok(B.filter(x=>image(x,i)===i).length%2===1);
}
assert.equal(B.length*5,all.length);
const C=B.filter(x=>commute(z,x));
const D=B.filter(x=>image(x,image(t,0))===image(t,0));
const K=D.filter(x=>conj(x,t)===inv[x]);
assert.equal(IB.length,K.length);
for(const x of IB) assert.deepEqual(new Set(K.map(k=>conj(x,k))),new Set(IB));
assert.deepEqual(new Set(C.flatMap(c=>K.map(k=>mul(c,inv[k])))),new Set(B));
assert.equal(D.filter(x=>commute(z,x)).length,D.filter(x=>commute(t,x)).length);
const outsideInvolutions=I.filter(outside);
assert.deepEqual(new Set(outsideInvolutions.map(x=>conj(z,x))),new Set(outsideInvolutions));
for(const g of all.filter(outside)) {
  const gz=conj(z,g);
  let y=mul(z,gz), j=1, r=y;
  while(r!==0) {r=mul(r,y);j++;assert.ok(j<=all.length);}
  assert.equal(j%2,1);
  let u=z;
  for(let i=0;i<(j+1)/2;i++) u=mul(u,y);
  assert.ok(involution(u)&&commute(mul(u,inv[g]),z));
}
const L=generated(I,mul);
assert.deepEqual(new Set(L),new Set(all.filter(g=>last[g]===0)));
const O=L.filter(g=>perm[g]===0);
assert.equal(O.length,81);
assert.ok(O.every(x=>!outside(x)));
assert.ok(O.some(x=>!commute(x,z)));
assert.equal(new Set(L.map(x=>perm[x])).size,60);
assert.equal(new Set(L.filter(x=>!outside(x)).map(x=>perm[x])).size,12);
const E=IB.filter(x=>vec[x]===0);
assert.equal(E.length,3);
const fixedInOdd=E.flatMap(e=>O.filter(o=>commute(e,o)));
assert.deepEqual(new Set(generated(fixedInOdd,mul)),new Set(O));
console.log('odd extension | A='+all.length+' | B='+B.length+' | I(B)='+IB.length+' | K='+K.length+
  ' | L='+L.length+' | O(L)='+O.length+' | L/O(L)='+L.length/O.length);

// Nonabelian odd test for four-group central lifting, with the Heisenberg
// group of order p^3 and the action (x,y,z) -> (sx,ty,stz).
for(const p of [3,5,7]) {
  const H=range(p**3), code=(a,b,c)=>a%p+p*(b%p+p*(c%p));
  const coords=H.map(i=>[i%p,Math.floor(i/p)%p,Math.floor(i/(p*p))]);
  const prod=(i,j)=>{
    const [a,b,c]=coords[i], [x,y,z]=coords[j];
    return code(a+x,b+y,c+z+a*y);
  };
  const Z=H.filter(i=>H.every(j=>prod(i,j)===prod(j,i)));
  assert.equal(Z.length,p);
  const centralizers=[];
  for(const [s,t] of [[p-1,1],[1,p-1],[p-1,p-1]]) {
    const phi=coords.map(([x,y,z])=>code(s*x,t*y,s*t*z));
    for (const i of H) for (const j of H)
      assert.equal(phi[prod(i,j)],prod(phi[i],phi[j]));
    const fixed=H.filter(i=>phi[i]===i);
    for(const i of H) if(phi[i]%(p*p)===i%(p*p))
      assert.ok(fixed.some(h=>h%(p*p)===i%(p*p)));
    centralizers.push(...fixed);
  }
  assert.deepEqual(new Set(generated(centralizers,prod)),new Set(H));
  console.log('four-group | Heisenberg p='+p+' | order='+H.length+' | center='+Z.length);
}
