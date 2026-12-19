// HS and Ru calculations for BinaryActors.md.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {strongOrder} from './strong-order.mjs';
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const {groups}=read('./binary-data.json'),rows=read('../Shared/catalogue_data/words.json').rows;
function run(name,d){
  const X=d.generators,n=X[0].length;
  assert(n===20||n===28);
  for(const A of X)assert(A.length===n&&A.every(x=>Number.isInteger(x)&&x>=0&&x<2**n));
  const id=X[0].map((_,j)=>1<<j);
  const row=(v,M)=>{
    let z=0;
    while(v){const t=v&-v;z^=M[31-Math.clz32(t)];v-=t;}
    return z;
  };
  const act=(A,v)=>{
    let w=0;
    for(let j=0;j<n;j++){
      let t=A[j]&v;
      t^=t>>>16;t^=t>>>8;t^=t>>>4;
      w|=((0x6996>>>(t&15))&1)<<j;
    }
    return w;
  };
  const mul=(A,B)=>A.map(x=>row(x,B));
  const eq=(A,B)=>A.every((x,j)=>x===B[j]);
  const inv=A=>{
    const B=A.slice(),C=id.slice();
    for(let j=0;j<n;j++){
      let r=j;while(r<n&&!(B[r]&(1<<j)))r++;
      assert(r<n);
      for(const M of [B,C])[M[r],M[j]]=[M[j],M[r]];
      for(let k=0;k<n;k++)if(k!==j&&(B[k]&(1<<j))){
        B[k]^=B[j];C[k]^=C[j];
      }
    }
    assert(eq(B,id)&&eq(mul(C,A),id)&&eq(mul(A,C),id));return C;
  };
  const signed=Y=>Y.flatMap(x=>[x,inv(x)]);
  const word=(M,w)=>[...w].reduce((x,i)=>{assert(M[i]);return mul(x,M[i]);},id);
  const text=(M,s)=>word(M,[...s].map(c=>'aAbBcC'.indexOf(c)));
  const W=rows.find(r=>r.name===name),M=signed(X);
  assert.equal(W.generators,X.length);
  for(const w of W.words)assert(eq(word(M,w),id));
  const Y=d.recovery.map(s=>text(M,s)),L=signed(Y);
  assert(!eq(mul(Y[0],Y[1]),mul(Y[1],Y[0])));
  X.forEach((x,i)=>assert(eq(text(L,d.images[i]),x)));
  const info=strongOrder(Y,d.base,{id,mul,inv,eq,act});
  const expected=name==='HS'?[1100,280,144]:[4060,2304,300,13,4];
  assert.deepEqual(info.sizes,expected);
  const regs=(start,program)=>{
    const T=start.slice();
    for(const [i,j] of program){assert(T[i]&&T[j]);T.push(mul(T[i],T[j]));}
    return T;
  };
  const T=regs(Y,d.prog),U=d.q.map(j=>T[j]),over=d.factors.map(j=>T[j]);
  const R=regs(over,d.wprog);
  for(const [i,k] of d.check.entries())assert(eq(R[k],Y[i]));
  const oddPart=x=>{while(x%2===0)x/=2;return x;};
  const v=info.size/oddPart(info.size);
  const key=A=>A.join(',');
  const P=[id],seen=new Set([key(id)]);
  for(const x of P)for(const t of U){
    const z=mul(x,t),k=key(z);
    if(!seen.has(k)){P.push(z);seen.add(k);assert(P.length<=v);}
  }
  assert.equal(P.length,v);
  // x Z_i central in P/Z_i iff x t belongs to (t x) Z_i for all generators t.
  const next=Z=>P.filter(x=>U.every(t=>{
    const a=mul(t,x),b=mul(x,t);
    return Z.some(z=>eq(b,mul(a,z)));
  }));
  const Z=next([id]),Z2=next(Z),Z3=next(Z2);
  const Q=name==='HS'?P.filter(x=>Z3.every(t=>eq(mul(t,x),mul(x,t)))):Z3;
  assert(1<Z.length&&Z.length<Q.length&&Q.length<P.length);
  const norm=(g,S)=>{
    const K=new Set(S.map(key)),h=inv(g);
    return S.every(x=>K.has(key(mul(mul(g,x),h))));
  };
  assert(norm(over[0],Z)&&norm(over[1],Q));
  assert(!norm(over[0],Q)&&!norm(over[1],Z));
  console.log(name,'order',info.size,'orbit sizes',info.sizes,'extensions',info.rounds,'U,Z1,Z2,Z3,Q',[P,Z,Z2,Z3,Q].map(L=>L.length));
}
run('HS',groups.HS);run('Ru',groups.Ru);
