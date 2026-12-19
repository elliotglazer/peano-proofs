// Root-row and displacement checks for the octagon, over characteristic two.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const {F4}=JSON.parse(readFileSync(new URL('../../../B6/half-data.json',import.meta.url)));
const {n,roots}=F4;
assert.equal(n,26);
const I=Array.from({length:n},(_,i)=>1<<i);
const key=M=>M.join(','),same=(M,N)=>M.every((x,i)=>x===N[i]);
const add=(M,N)=>M.map((x,i)=>x^N[i]);
const mul=(...Ms)=>Ms.reduce((A,B)=>A.map(v=>{
  let s=0;
  while(v){const b=v&-v;s^=B[31-Math.clz32(b)];v-=b;}
  return s;
}));
const power=(M,n)=>{let A=I;for(;n;n>>=1,M=mul(M,M))if(n&1)A=mul(A,M);return A};
const rank=A=>{
  A=A.slice();let k=0;
  for(const j of I){
    const x=A.find(r=>r&j);if(!x)continue;
    A=A.map(r=>r&j?r^x:r);k++;
  }
  return k;
};
const array=(i,sgn)=>{
  const M=I.map(()=>0);const data=roots.find(([s,j])=>j===i&&s===sgn).slice(2);
  for(const coeff of data)for(const [a,b,x] of coeff)M[a]^=(x&1)<<b;
  return M;
};
const X=[0,1,2,3].map(i=>array(i,1));
const w=X.map((x,i)=>mul(x,array(i,-1),x));
const S=mul(w[0],w[3]),R=power(mul(w[1],w[2]),2);
const W=power(mul(S,R),4);
const t=mul(X[0],X[3]);
const h=mul(w[1],X[2],w[1]); // 0110
const z=mul(h,w[2],X[1],w[2]); // 0110 and 0120
const r=mul(X[1],X[2],h);
assert(same(power(r,2),z));assert(same(power(r,4),I));
assert(same(r,mul(X[2],X[1],w[2],X[1],w[2])));
const rows=[];
for(let j=0,F=I,L=I;j<8;j++){
  const g=j&1?R:S;
  rows.push(mul(F,j&1?r:t,L));
  F=mul(F,g);L=mul(g,L);
}
const generate=(g,limit)=>{
  const list=[I],seen=new Set([key(I)]);
  for(const a of list)for(const b of g){
    const c=mul(a,b),k=key(c);
    if(!seen.has(k)){seen.add(k);list.push(c);}
    assert(list.length<=limit);
  }
  return list;
};
const U=generate(rows,4096);assert.equal(U.length,4096);
const inv=U.slice(1).filter(a=>same(mul(a,a),I));
const disp=M=>rank(add(M,I));
const summary=l=>Object.fromEntries([...new Set(l)].sort((a,b)=>a-b).map(i=>[i,l.filter(t=>i===t).length]));
console.log('native ranks t z w0',...[t,z,W].map(disp));
console.log('involutions',inv.length,summary(inv.map(disp)));
for(const g of [t,z,W])console.log('C_U',U.filter(u=>same(mul(u,g),mul(g,u))).length);

const conjugates=(a,x,y)=>same(mul(a,x),mul(y,a));
const z4=power(rows[3],2),B=mul(rows[3],rows[5]),G=mul(r,R,r,t,S);
const verify=(b,g)=>{
  assert(conjugates(S,rows[3],rows[5]));
  assert(conjugates(S,rows[4],rows[4]));
  assert(conjugates(b,S,mul(S,rows[4])));
  assert(conjugates(g,mul(z,z4),rows[4]));
  assert(conjugates(R,z4,z4));assert(conjugates(r,z4,z4));
  assert(conjugates(rows[1],t,t));
  assert(same(mul(rows[2],rows[5],rows[2],power(rows[5],3)),z4));
  assert.deepEqual([t,z,W].map(disp),[12,10,12]);
};
verify(B,G);
assert.throws(()=>verify(rows[3],G));
assert.throws(()=>verify(B,mul(R,r,t,S)));
assert.throws(()=>verify(B,I));
console.log('reflection, fusion, centralization and derived identities passed; 3 perturbations rejected');

// Check root intervals without symbolic square roots.
const labels=['1000 0001','1100 0011 1122 1111','1222 1121',
 '0122 1110 2342 1232','1242 1221','1120 0111 1342 1231',
 '1220 0121','0100 0010 0120 0110'].map(l=>l.split(' ').map(s=>[...s].map(Number)));
const id=new Map();
for(const [j,l] of labels.entries())for(const v of l)id.set(key(v),j);
assert.equal(id.size,24);
const C=[[2,-1,0,0],[-1,2,-2,0],[0,-1,2,-1],[0,0,-1,2]];
const ref=(v,i)=>v.map((x,j)=>j===i?x-v.reduce((s,z,k)=>s+z*C[k][i],0):x);
const word=(v,l)=>l.reduceRight(ref,v);
for(const [j,l] of labels.entries())for(const v of l){
  const check=(w,i)=>{if(i===-1){assert.equal(id.get(key(w.map(x=>-x))),j);}
                        else assert.equal(id.get(key(w)),i);};
  check(word(v,[0,3]),j?8-j:-1);check(word(v,[1,2,1,2]),j<7?6-j:-1);
  assert.deepEqual(word(v,[0,3,1,2,1,2,0,3,1,2,1,2,0,3,1,2,1,2,0,3,1,2,1,2]),
                   v.map(x=>-x||0));
  for(let i=j+1;i<8;i++)for(const u of labels[i])
    for(let a=1;a<6;a++)for(let b=1;b<6;b++){
      const k=id.get(key(v.map((x,t)=>a*x+b*u[t])));
      if(k!==undefined)assert(j<k&&k<i);
    }
}
console.log('24 roots checked for ordered intervals, endpoint actions and opposition');

// Redundant q=2 check. Greedily order the basis by least unused group index.
const elements=[I,...inv],num=new Map(elements.map((x,i)=>[key(x),i]));
const products=elements.map(x=>elements.map(y=>num.get(key(mul(x,y)))));
const ranks=elements.map(disp),all=[],pure=[];
function extend(group,start,small){
  const d=Math.log2(group.length);all[d]=(all[d]??0)+1;
  if(small)pure[d]=(pure[d]??0)+1;
  assert(d<=5&&(!small||d<=2));
  for(let i=start;i<elements.length;i++){
    const add=group.map(j=>products[i][j]);
    if(!add.every(j=>j!==undefined&&j>=i))continue;
    extend([...group,...add],i+1,small&&add.every(j=>ranks[j]===10));
  }
}
extend([0],1,true);
console.log('elementary subgroups by dimension',all,'pure smaller type',pure);
