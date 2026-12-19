// Folded F4 and its C2 node pair, in the two characteristic-two audit models.
// Each matrix row over F2 is a bitset of at most 26 positions.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const {C2,F4}=JSON.parse(readFileSync(new URL('./half-data.json',import.meta.url)));
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i)), range=n=>seq(n,i=>i);
const basis=(n,i)=>range(n).map(j=>+(j===i));
const key=v=>v.join(',');
const eye=n=>range(n).map(j=>1<<j);
const equals=(x,y)=>x.length===y.length&&x.every((v,i)=>v===y[i]);
const sum=(A,B)=>A.map((x,i)=>x^B[i]);
const neg=v=>v.map(x=>-x),positive=v=>v.every(x=>x>=0);
const times=(...M)=>M.reduce((A,B)=>A.map(a=>{
  let t=0;
  while(a){const k=a&-a;t^=B[31-Math.clz32(k)];a-=k;}
  return t;
}));
const high=(U,V)=>times(U,V,U,V);
const perm=(a,b)=>b.map(j=>a[j]);
function check(data,C,lengths){
  const {n,roots,weights,exponents}=data,d=C.length,D=range(d),N=range(n);
  const I=eye(n),Z=I.map(()=>0);
  assert.equal(n,weights.length);assert(n<=26);
  const matrix=triples=>{const A=Z.slice();for(const [i,j,z] of triples)A[i]^=(z&1)<<j;return A;};
  const letter=(i,s)=>roots.find(([t,j])=>s===t&&i===j).slice(2).map(matrix);
  const at1=p=>p.reduce(sum),plus=D.map(i=>letter(i,1)),minus=D.map(i=>letter(i,-1));
  const w=D.map(i=>times(at1(plus[i]),at1(minus[i]),at1(plus[i])));
  const ref=(v,i)=>v.map((x,j)=>x-(j===i?v.reduce((s,t,k)=>s+t*C[k][i],0):0));
  const change=(v,i)=>v.map((x,j)=>x-v[i]*C[i][j]);
  const newWeight=v=>D.map(i=>v.reduce((s,x,j)=>s+x*C[j][i],0));
  const piv=A=>{const i=A.findIndex(x=>x!==0);assert(i!==-1);return [i,31-Math.clz32(A[i]&-A[i])];};
  const same=(p,t)=>{assert.equal(p.length,t.length);p.forEach((A,i)=>assert(equals(A,t[i])));};
  for(const p of [...plus,...minus]){
    const [e,a,b]=p;
    assert(equals(e,I));
    for(const x of [a,b])for(const y of [a,b])assert(equals(times(x,y),Z));
  }
  for(const i of D){
    assert(equals(times(w[i],w[i]),I));
    for(const a of N)for(const b of N)if(w[i][a]&(1<<b))
      assert(equals(weights[a],change(weights[b],i)));
  }
  const table=new Map(D.map(i=>[key(basis(d,i)),{v:basis(d,i),p:plus[i],len:lengths[i],e:exponents[i]}]));
  for(const a of table.values())for(const i of D){
    const v=ref(a.v,i),p=a.p.map(x=>times(w[i],x,w[i]));
    const b=table.get(key(v));
    if(b){same(p,b.p);assert.equal(a.len,b.len);assert.equal(a.e,b.e);}
    else table.set(key(v),{v,p,len:a.len,e:a.e});
  }
  const root=[...table.values()];
  assert.equal(root.length,d===4?48:8);
  const find=v=>{const b=table.get(key(v));assert(b);return b;};
  root.forEach((a,i)=>a.i=i);
  for(const i of D)same(minus[i],find(neg(basis(d,i))).p);
  for(const a of root){
    assert(positive(a.v)||positive(neg(a.v)));a.pos=positive(a.v);
    if(a.pos)for(const i of D)assert.equal(positive(ref(a.v,i)),!equals(a.v,basis(d,i)));
    const u=newWeight(a.v);
    for(const k of range(a.p.length))for(const i of N)for(const j of N)if(a.p[k][i]&(1<<j))
      for(const t of D)assert.equal(weights[i][t]-weights[j][t],k*u[t]||0);
    a.pivot=piv(a.p[1]);a.x=at1(a.p);
    assert(equals(times(a.x,a.x),I));
    const partner=D.map(i=>a.v[d-1-i]*lengths[d-1-i]/a.len);
    a.dual=find(partner).i;
  }
  for(const a of root){
    const b=root[a.dual];assert.equal(b.dual,a.i);assert.equal(a.e*b.e,2);
    for(const j of D)assert.equal(find(ref(a.v,j)).dual,find(ref(b.v,d-1-j)).i);
  }
  const comm=new Map();
  for(const a of root)for(const b of root){
    if(a===b||equals(a.v,neg(b.v)))continue;
    let M=high(a.x,b.x);const terms=[];
    for(let k=2;k<=5;k++)for(let i=1;i<k;i++){
      const j=k-i,v=a.v.map((x,m)=>i*x+j*b.v[m]),t=table.get(key(v));
      if(!t)continue;
      const [r,s]=t.pivot;
      if(M[r]&(1<<s)){terms.push([i,j]);M=times(t.x,M);}
    }
    assert(equals(M,I));comm.set(a.i+','+b.i,terms);
  }
  const id={s:range(root.length),M:I};
  const gens=D.map(i=>({s:root.map(a=>find(ref(a.v,i)).i),M:w[i]}));
  const mul=(x,y)=>({s:perm(x.s,y.s),M:times(x.M,y.M)});
  const W=new Map([[key(id.s),id]]);
  for(const x of W.values())for(const y of gens){
    const z=mul(x,y),k=key(z.s),z0=W.get(k);
    if(z0)assert(equals(z.M,z0.M));else W.set(k,z);
  }
  assert.equal(W.size,d===4?1152:8);
  const nonzero=weights.filter(v=>v.some(t=>t!==0));
  assert.equal(nonzero.length,new Set(nonzero.map(key)).size);
  assert.equal(W.size,new Set([...W.values()].map(x=>key(x.M))).size);
  const fixed=[...W.values()].filter(x=>root.every(a=>x.s[a.dual]===root[x.s[a.i]].dual));
  assert.equal(fixed.length,d===4?16:2);
  console.log(n,'roots',root.length,'commutators',comm.size,'W',W.size,'fixed',fixed.length);
  return {I,w,gens,root,find,comm,W,fixed,id,mul};
}
const C=check(C2,[[2,-1],[-2,2]],[1,2]);
const K=check(F4,[[2,-1,0,0],[-1,2,-2,0],[0,-1,2,-1],[0,0,-1,2]],[2,2,1,1]);
function diagram(){
  const f=a=>K.find([0,a.v[1],a.v[0],0]);
  for(const a of C.root){
    assert.equal(f(a).dual,f(C.root[a.dual]).i);
    for(const b of C.root)assert.deepEqual(C.comm.get(a.i+','+b.i),K.comm.get(f(a).i+','+f(b).i));
    for(const i of [0,1])assert.equal(f(C.root[C.gens[i].s[a.i]]).i,K.gens[2-i].s[f(a).i]);
  }
  for(const i of [0,3])for(const j of [0,3])if(i!==j)for(const a of [1,-1])for(const b of [1,-1]){
    const p=K.find(basis(4,i).map(x=>a*x)),t=K.find(basis(4,j).map(x=>b*x));
    assert.deepEqual(K.comm.get(p.i+','+t.i),[]);
  }
}
diagram();

const word=(D,ns)=>ns.reduce((x,j)=>D.mul(x,D.gens[j]),D.id);
const S=word(K,[0,3]),R=word(K,[1,2,1,2]);
const A=K.root.filter(a=>a.pos&&a.v[1]===0&&a.v[2]===0).map(a=>a.i);
const B=K.root.filter(a=>a.pos&&a.v[0]===0&&a.v[3]===0).map(a=>a.i);
assert.deepEqual([A.length,B.length],[2,4]);
const folded=[],fixed=new Set(),number=[];
for(const start of [0,1]){
  let x=K.id;const lengths=[];
  for(let k=0;k<=8;k++){
    assert(K.fixed.some(t=>equals(t.s,x.s)));fixed.add(key(x.s));
    const inv=K.root.filter(a=>!a.pos&&K.root[x.s[a.i]].pos).map(a=>x.s[a.i]);
    assert.deepEqual(new Set(inv),new Set((start?folded.slice(8-k):folded.slice(0,k)).flatMap(b=>b.roots)));
    if(k>0&&k<8||!start)lengths.push(2**(inv.length/2));
    if(k===8)break;
    const i=(start+k)%2;
    const roots=(i?B:A).map(j=>x.s[j]);
    assert(roots.every(j=>K.root[j].pos&&roots.includes(K.root[j].dual)));
    if(!start)folded.push({roots,x,i});
    else assert.deepEqual(new Set(roots),new Set(folded[7-k].roots));
    x=K.mul(x,i?R:S);
  }
  number.push(...lengths);
}
assert.equal(fixed.size,16);assert.equal(number.reduce((a,b)=>a+b),8775);
assert.equal(new Set(folded.flatMap(b=>b.roots)).size,24);
for(const [k,b] of folded.entries()){
  const roots=b.roots.map(j=>K.root[j].v.join(''));
  console.log(k+1,b.i?'B':'A',roots.join(' '));
}
console.log('Cell sizes at two',number);
assert.deepEqual(range(8776).filter(n=>n>0&&8775%n===0&&[1,3,5].includes(n%128)),[1,3,5]);

function generated(gens) {
  const id=eye(gens[0].length),G=[id],seen=new Set([key(id)]);
  for(const g of G)for(const a of gens){
    const h=times(g,a),k=key(h);
    if(!seen.has(k)){seen.add(k);G.push(h);}
    assert(G.length<=4096);
  }
  return G;
}
function smallFixed(){
  const s=times(...A.map(j=>K.root[j].x));
  const labels=[0,1,3,2],fromChart=M=>labels.map(i=>labels.reduce((v,j,t)=>v|((M[i][j]&1)<<t),0));
  const z=fromChart([[1,1,0,1],[0,1,1,1],[0,0,1,1],[0,0,0,1]]);
  const J=fromChart(seq(4,i=>seq(4,j=>+(i+j===3))));
  assert(equals(word(C,[1,0,1,0]).M,J));
  let r=null;
  for(const mask of range(16)){
    const chosen=B.filter((j,t)=>mask&(1<<t));
    const v=chosen.map(j=>K.root[j].v);
    const y=times(C.I,...v.map(a=>C.find([a[2],a[1]]).x));
    if(!equals(y,z))continue;
    assert(r===null);r=times(K.I,...chosen.map(j=>K.root[j].x));
  }
  assert(r!==null);
  assert.equal(generated([s,times(S.M,s,S.M)]).length,6);
  assert.equal(generated([r,times(R.M,r,R.M)]).length,20);
  const U=folded.map(b=>{
    const inv=new Array(48);b.x.s.forEach((v,j)=>inv[v]=j);
    const t=K.fixed.find(a=>equals(a.s,inv));
    return times(b.x.M,b.i?r:s,t.M);
  });
  const upper=M=>M.every((row,j)=>(row&((2<<j)-1))===(1<<j));
  assert(U.every(upper));assert.equal(generated(U).length,4096);
  // Reduce by upper unitriangular column operations. This identifies cosets gU in H.
  const flag=M=>{
    const g=M.slice();
    let used=0;
    for(let i=0;i<g.length;i++){
      const col=1<<i;
      let j=0;while(j<g.length&&((used&(1<<j))||!(g[j]&col)))j++;
      assert(j<g.length);used|=1<<j;
      const extra=g[j]&-2*col;
      if(extra)for(let k=0;k<g.length;k++)if(g[k]&col)g[k]^=extra;
    }
    return g;
  };
  const all=[K.I],seen=new Map([[key(K.I),0]]),gens=[s,r,S.M,R.M];
  for(const v of all)for(const g of gens){
    const f=flag(times(g,v)),k=key(f);
    if(!seen.has(k)){seen.set(k,all.length);all.push(f);}
    assert(all.length<=8775);
  }
  assert.equal(all.length,8775);
  const orbit=(L,v,used)=>{
    const Q=[v];used.add(v);
    for(const i of Q)for(const g of L){
      const d=seen.get(key(flag(times(g,all[i]))));assert(d!==undefined);
      if(!used.has(d)){used.add(d);Q.push(d);}
    }
    return Q.length;
  };
  const used=new Set(),sizes=[];
  for(const j of range(all.length))if(!used.has(j))sizes.push(orbit(U,j,used));
  const sort=xs=>xs.slice().sort((a,b)=>a-b);
  assert.deepEqual(sort(sizes),sort(number));
  // These differences of conjugate generators and commutators lie in H'.
  const invert=A=>times(A,A,A);
  assert(U.every(v=>equals(times(v,invert(v)),K.I)));
  const normal=[];
  for(const [j,v] of U.entries()){
    const ref=U[j%2];
    normal.push(times(v,invert(ref)));
    for(const t of U)normal.push(times(v,t,invert(v),invert(t)));
  }
  const generators=[],inSub=new Set([key(K.I)]);
  for(const v of normal){
    if(inSub.has(key(v)))continue;
    generators.push(v);
    for(const g of generated(generators))inSub.add(key(g));
  }
  const count=new Set(),sizesD=[];
  for(const j of range(all.length))if(!count.has(j))sizesD.push(orbit(generators,j,count));
  assert.equal(inSub.size,2048);
  assert.deepEqual(sort(sizesD),[1,2,4,8,8,16,32,64,64,128,256,512,512,1024,1024,1024,2048,2048]);
  console.log('Flag count',all.length,'U orbits',sort(sizes));
  console.log('Subgroup in U intersect H-derived',inSub.size,'orbits',sort(sizesD));
}
smallFixed();
