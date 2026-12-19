// Direct overgroups for the v2 Held presentation, from Held.md.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {strongOrder} from './strong-order.mjs';
const data=f=>JSON.parse(readFileSync(new URL(f,import.meta.url),'utf8'));
const D=data('./held-data.json');
const row=data('../Shared/catalogue_data/words.json').rows.find(r=>r.name==='He');
const d=50,n=8330;
const key=v=>Buffer.from(v).toString('base64');
const field=s=>{assert(/^[0-6]+$/.test(s));return Uint8Array.from([...s].map(Number));};
const seeds=D.seeds.map(field),v0=field(D.root);
assert.equal(v0.length,d);assert(seeds.every(A=>A.length===d*d));
const action=(A,x)=>{
  const y=new Uint8Array(d);
  for(let i=0;i<d;i++){
    let k=0;for(let j=0;j<d;j++)k+=A[d*i+j]*x[j];
    y[i]=k%7;
  }
  return y;
};
const orbit=[v0],pos=new Map([[key(v0),0]]);
const gens=seeds.map(()=>new Uint16Array(n));
for(let j=0;j<orbit.length;j++)for(const [i,A] of seeds.entries()){
  const v=action(A,orbit[j]),k=key(v);
  if(!pos.has(k)){pos.set(k,orbit.length);orbit.push(v);assert(orbit.length<=n);}
  gens[i][j]=pos.get(k);
}
assert.equal(orbit.length,n);
const id=Uint16Array.from({length:n},(_,i)=>i);
const mul=(a,b)=>{const t=new Uint16Array(n);for(let i=0;i<n;i++)t[i]=a[b[i]];return t;};
const inv=a=>{const t=new Uint16Array(n);for(let i=0;i<n;i++)t[a[i]]=i;return t;};
const eq=(a,b)=>{for(let i=0;i<n;i++)if(a[i]!==b[i])return false;return true;};
const pow=(a,k)=>k===0?id:k===1?a:k%2?mul(a,pow(a,k-1)):pow(mul(a,a),k/2);
const conjugate=(g,x)=>mul(mul(g,x),inv(g));
const signed=gens.flatMap(x=>[x,inv(x)]);
for(const x of gens)assert(eq(mul(x,inv(x)),id)&&eq(mul(inv(x),x),id));
assert.equal(gens.length,row.generators);
for(const w of row.words)assert(eq(w.reduce((t,j)=>mul(t,signed[j]),id),id));
const T=gens.slice();
for(const [i,j] of D.prog){assert(T[i]&&T[j]);T.push(mul(T[i],T[j]));}
const S=D.q.map(i=>T[i]);
const base=[0,1,3,4,2];
const label=x=>base.map(i=>x[i]).join(',');
const U=[id],index=new Map([[label(id),0]]);
for(const x of U)for(const t of S){
  const v=mul(x,t),k=label(v);
  if(!index.has(k)){index.set(k,U.length);U.push(v);assert(U.length<=1024);}
  else assert(eq(v,U[index.get(k)]));
}
assert.equal(U.length,1024);
const z=U[5],t=U[449];
const get=(digits,target)=>{
  const g=[...digits].reduce((x,b)=>mul(x,gens[+b]),id);
  const v=mul(conjugate(g,z),target);
  let m=1;while(m<100&&!eq(pow(v,m),id))m++;
  assert(m<100&&m%2===1);
  const u=mul(pow(v,(m-1)/2),g);
  assert(eq(conjugate(u,z),target));
  console.log('Transport order',m);
  return u;
};
const a=get(D.words[0],z),b=mul(get(D.words[1],t),a);
const inU=x=>{const k=index.get(label(x));return k!==undefined&&eq(x,U[k]);};
const next=Z=>U.filter(x=>S.every(y=>{
  const v=mul(inv(mul(y,x)),mul(x,y));
  return Z.some(t=>eq(v,t));
}));
const Z=next([id]),Z2=next(Z),Z3=next(Z2);
const Q=U.filter(x=>Z3.every(y=>eq(mul(x,y),mul(y,x))));
assert.deepEqual([Z.length,Z2.length,Z3.length,Q.length],[2,8,64,16]);
assert(Z.includes(z)&&Q.includes(t)&&!eq(t,z));
for(const x of Z)assert(Z.some(y=>eq(y,conjugate(a,x))));
for(const x of Q)assert(Q.some(y=>eq(y,conjugate(b,x))));
assert(!Q.every(x=>Q.some(y=>eq(y,conjugate(a,x)))));
assert(!Z.some(y=>eq(y,conjugate(b,z))));
const info=strongOrder([a,b],base,{id,mul,inv,eq,act:(g,i)=>g[i]},n,gens);
assert.deepEqual(info.sizes,[8330,4480,27,2,2]);
assert.equal(info.size,4030387200);
assert.equal(info.size%U.length,0);assert.equal((info.size/U.length)%2,1);
console.log('He order',info.size,'base orbits',info.sizes,'chain extensions',info.rounds);
console.log('Sylow and characteristic subgroup sizes',[U,Z,Z2,Z3,Q].map(L=>L.length));
