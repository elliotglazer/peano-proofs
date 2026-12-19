// A contained-translate example for Translate.md. No extra packages.
// H0 = (C4)^2 semidirect S3 via the coordinate-sum-zero plane over Z/4.
import assert from 'node:assert/strict';
const range=n=>Array.from({length:n},(_,i)=>i);
const vec=v=>[v&3,v>>2&3,(-v-(v>>2))&3];
const perms=[[0,1,2],[1,0,2],[2,1,0],[0,2,1],[1,2,0],[2,0,1]];
const H=range(96), Q=range(16), S=range(32);
const table=H.map(u=>H.map(v=>{
  const p=perms[u>>4], q=perms[v>>4];
  const i=perms.findIndex(r=>r.every((a,j)=>a===q[p[j]]));
  const x=vec(u), y=vec(v);
  return i*16+((x[0]+y[p[0]])&3)+4*((x[1]+y[p[1]])&3);
}));
const mul=(u,v)=>table[u][v];
const inv=H.map(u=>H.find(v=>!mul(u,v)));
const conj=(u,v)=>mul(inv[v],mul(u,v));
const comm=(u,v)=>mul(inv[u],conj(u,v));
for(const a of H)for(const b of H)for(const c of H)
  if(mul(mul(a,b),c)!==mul(a,mul(b,c)))assert.fail('associativity');
const key=L=>[...L].sort((a,b)=>a-b).join('.');
function close(gens) {
  const A=new Set([0]);
  for(const u of A)for(const g of gens)A.add(mul(u,g));
  return [...A];
}
function largest(K) {
  const E=new Map([['0',[0]]]);
  const I=K.filter(v=>!mul(v,v));
  for(const A of E.values())for(const v of I)
    if(!A.includes(v)&&A.every(a=>!comm(a,v))) {
      const C=A.concat(A.map(a=>mul(a,v)));E.set(key(C),C);
    }
  const order=Math.max(...[...E.values()].map(A=>A.length));
  return [...E.values()].filter(A=>A.length===order);
}
const omega=K=>K.filter(v=>!mul(v,v)&&K.every(a=>!comm(a,v)));
const Max=largest(S), D=close(Max.flat()), Z=omega(S), U=omega(Q);
const Phi=close(S.map(v=>mul(v,v))); // quotient of exponent two is abelian
assert.deepEqual([Max.length,Max[0].length,D.length,Z.length,U.length],[3,4,16,2,4]);
assert.equal(key(omega(D)),key(Z));assert.equal(key(omega(Phi)),key(U));
assert(U.every(u=>H.every(a=>U.includes(conj(u,a)))));
assert.equal(key(S.filter(v=>U.every(a=>!comm(v,a)))),key(Q));
assert.equal(new Set(H.map(v=>U.map(a=>conj(a,v)).join('.'))).size,6);
const t=16, g=32;
assert.equal(mul(t,t),0);assert.equal(mul(g,g),0);
assert.equal(close([...S,conj(t,g)]).length,H.length);
assert(!Z.includes(conj(Z[1],g)));

// Work in H0 x H0 and use H1=H0 x S, H2=S x H0. Every largest
// elementary subgroup of the product Sylow is a product by projection.
const product=(K,L)=>K.flatMap(u=>L.map(v=>96*u+v));
const pair=(op,a,b)=>96*op(Math.floor(a/96),Math.floor(b/96))+op(a%96,b%96);
const act=(K,g)=>K.map(v=>pair(conj,v,g));
const commuting=(K,L)=>K.every(a=>L.every(b=>!pair(comm,a,b)));
const swap=K=>K.map(v=>96*(v%96)+Math.floor(v/96));
const subset=(K,L)=>K.every(v=>L.includes(v));
const intersection=(K,L)=>K.filter(v=>L.includes(v));
const join=(K,L)=>[...new Set(K.flatMap(a=>L.map(b=>pair(mul,a,b))))];
const Ui=product(U,[0]),Uj=swap(Ui),Yi=product(U,Z),Yj=swap(Yi);
const Qi=product(Q,S),Qj=swap(Qi);
const Ei=product(U,D),Ej=swap(Ei),g1=96*g,g2=g;
const hull=product(U,U);
assert.equal(key(omega(Phi)),key(U)); // Omega_1 Z(Phi(S x S)) = U x U.
assert(subset(hull,Qi)&&subset(hull,Qj));
assert.notEqual(key(Yi),key(Yj));
assert.equal(key(join(Yj,act(Yj,g1))),key(hull));
assert(subset(hull,Ei)&&subset(hull,Ej));
assert(commuting(hull,hull));
assert(subset(act(Yj,g1),hull));
assert(subset(act(Yi,g2),hull));
for(const v of H){
  assert.equal(key(act(hull,96*v)),key(hull));
  assert.equal(key(act(hull,v)),key(hull));
}
let count=0;
for(const I of Max)for(const J of Max) {
  const A=product(I,J);
  if(subset(A,Qi))continue;
  const A1=join(intersection(A,Qi),Ui);
  const A0=join(intersection(A1,Qj),Uj);
  assert.equal(A0.length,A.length);assert(subset(Yi,A0)&&subset(Yj,A0));
  const L=act(Yj,g1),R=act(act(Yi,g2),g1);
  const M=join(A0.filter(v=>commuting([v],L)),L);
  assert.equal(M.length,A.length);assert(subset(R,M));
  for(const v of A)assert.equal(key(act(M,v)),key(M));
  assert(subset(act(A0,g1),Qj));
  count++;
}
assert.equal(count,6);
console.log('contained example H',H.length*S.length,'Sylow',S.length**2,
  'coordinate kernel',Qi.length,'largest outside',count,'characteristic hull',hull.length);
