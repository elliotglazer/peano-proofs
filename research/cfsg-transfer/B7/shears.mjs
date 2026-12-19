// Independent small-action checks for Shears.md and FixedKernel.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
const nonzero=n=>list(n).slice(1);
function gl(r){
  const q=2**r;
  const tables=[];
  for(let i=0;i<2**(r*r);i++){
    const f=[0];
    for(let m=1,z=i;m<q;m*=2,z>>=r)
      for(let j=0;j<m;j++)f[m+j]=f[j]^(z&(q-1));
    if(new Set(f).size===q)tables.push(f);
  }
  return tables;
}
function opposite(r){
  const q=2**r,G=gl(r),u=nonzero(q),I=list(2*r,i=>1<<i);
  const W=u,D=u.map(t=>q*t);
  const key=v=>v.slice().sort((a,b)=>a-b).join();
  const seen=new Map();
  let odd=0,even=0,ti=0;
  for(const f of G)for(const g of G){
    // x and y are involutions, xy the rotation.
    const x=v=>v^f[v>>r],y=v=>v^(g[v&(q-1)]<<r),rot=v=>x(y(v));
    let a=I,n=0;
    do {a=a.map(rot);n++;assert(n<=2*q*q)}while(a.some((v,i)=>v!==I[i]));
    if(n%2)odd++;else even++;
    const family=new Map([[key(W),W],[key(D),D]]);
    for(const t of family.values()){
      const s=t.map(rot);
      if(!family.has(key(s)))family.set(key(s),s);
    }
    const vectors=new Set([...family.values()].flat());
    if(vectors.size!==family.size*(q-1))continue;
    ti++;assert(n%2);
    // Odd dihedral products must identify the two axes by conjugacy.
    let w=W;
    for(let i=0;i<(n-1)/2;i++)w=w.map(rot);
    if(key(w)!==key(D))w=w.map(rot);
    assert.equal(key(w),key(D));
    seen.set(n,1+(seen.get(n)??0));
  }
  assert(odd&&even&&ti);
  console.log("Opposite shear pairs over F2 of rank",r,"odd",odd,"even",even,
    "disjoint images by order",Object.fromEntries(seen));
}
opposite(2);opposite(3);

// Test the shortcut of every directed cycle with two-bit blocks.
// In length three the predecessor is also the successor of the next vertex.
const maps=gl(2);
for(const n of [3,4,5,6]){
  let checks=0;
  for(const a of maps)for(const b of maps)for(const c of maps){
    const image=(v,i)=>(v>>>(2*i))&3;
    const generator=(i,f)=>v=>v^(f[image(v,(i+n-1)%n)]<<(2*i));
    const x=generator(0,a),y=generator(1,b),z=generator(2,c);
    const V=i=>nonzero(4).map(t=>t<<(2*i));
    const u=v=>y(x(y(v)));
    const pred=V(n-1),now=V(0).map(y);
    assert(pred.every(t=>t===y(t)));
    assert(now.every(t=>t!==z(t)));
    assert.deepEqual(new Set(pred.map(t=>u(t)^t)),new Set(now));
    assert.deepEqual(new Set(now.map(t=>z(t)^t)),new Set(V(2)));
    checks++;
  }
  console.log("Cycle length",n,"invertible parameter triples",checks);
}

// Dihedral actions with an odd normal cyclic subgroup. Encode the
// split representation over F_(2^r) as a 2r-dimensional binary space.
for(const r of [2,3,4,5,6]){
  const q=2**r,poly={4:7,8:11,16:19,32:37,64:67}[q];
  const mul=(a,b)=>{
    let v=0;
    for(;b;b>>=1){if(b&1)v^=a;a<<=1;if(a&q)a^=poly}
    return v;
  };
  const nz=nonzero(q),inv=nz.map(x=>nz.find(y=>mul(x,y)===1));
  const W=nz.map(x=>x+q*x),swap=v=>(v&(q-1))*q+(v>>r);
  const K=nz.map((a,i)=>v=>mul(v&(q-1),a)+q*mul(v>>r,inv[i]));
  const all=K.flatMap(k=>[k,v=>swap(k(v))]);
  const E=list(q*q);
  assert.equal(new Set(K.flatMap(k=>W.map(k))).size,(q-1)**2);
  assert.equal(all.filter(k=>W.every(v=>k(v)===v)).length,2);
  assert.equal(all.filter(k=>E.every(v=>k(swap(v))===swap(k(v)))).length,2);
  assert.equal(all.filter(k=>E.every(v=>k(v)===v)).length,1);
  // An element of the odd kernel fixing any nonzero vector on this
  // diagonal is the identity.
  for(const v of W)assert.equal(K.filter(k=>k(v)===v).length,1);
  console.log("Split dihedral action, odd kernel",q-1,"pointwise stabilizer",2);
}

// Upper unitriangular UT4(4), the full order is 4096.
// Iterate the centers in FixedKernel.md, independently recover the
// largest normal subgroup fixed by the automorphism using its difference
// subgroup and a direct check of invariant conjugacy classes.
const m4=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]];
const roots=[[0,1],[1,2],[2,3],[0,2],[1,3],[0,3]];
const Q=list(4096),entry=(x,i)=>(x>>>(2*i))&3;
const terms=[[0,1,3],[1,2,4],[0,4,5],[3,2,5]];
function mult(x,y){
  let z=x^y;
  for(const [i,j,k] of terms)z^=m4[entry(x,i)][entry(y,j)]<<(2*k);
  return z;
}
const inverse=Q.map(x=>mult(x,mult(x,x)));
const conj=(x,y)=>mult(inverse[y],mult(x,y));
const basic=[1,2,4,8,16,32];
const comm=Q.map(x=>basic.map(s=>mult(inverse[x],conj(x,s))));
const classes=[];
const used=new Set();
for(const x of Q)if(!used.has(x)){
  const c=new Set([x]);
  for(const y of c)for(const g of basic)c.add(conj(y,g));
  classes.push([...c]);for(const y of c)used.add(y);
}
assert.equal(used.size,Q.length);
for(const a of [[0,1,2],[1,2,0],[1,1,1],[1,0,0],[0,0,0]]){
  const w=roots.map(([i,j])=>[1,2,3][a.slice(i,j).reduce((x,y)=>x+y,0)%3]);
  const u=x=>w.reduce((z,b,t)=>z^(m4[entry(x,t)][b]<<(2*t)),0);
  const fixed=Q.filter(x=>u(x)===x);
  let F=new Set([0]);
  const stages=[1];
  for(;;){
    const next=new Set(fixed.filter(x=>comm[x].every(c=>F.has(c))));
    assert([...F].every(x=>next.has(x)));
    if(F.size===next.size)break;
    F=next;stages.push(F.size);
  }
  const byClass=new Set(classes.filter(c=>c.every(x=>u(x)===x)).flat());
  const differences=[...new Set(Q.map(x=>mult(inverse[x],u(x))))];
  const byK=new Set(fixed.filter(x=>differences.every(d=>mult(x,d)===mult(d,x))));
  assert.deepEqual(F,byClass);assert.deepEqual(F,byK);
  if(a.join()==="0,1,2")assert.deepEqual(stages,[1,4,16]);
  console.log("UT4(4) simple root weights",a,"fixed kernel stages",stages);
}
