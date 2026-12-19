// Small primitive actors with one class of involutions. Direct finite checks.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
import {checkedTuple} from '../B5/tuple.mjs';
const data=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const tuples=data('../B5/eights.json'),rows=data('../Shared/catalogue_data/words.json').rows;
tuples.M11={perms:['3498705a162','758634921a0'].map(s=>[...s].map(x=>parseInt(x,16)))};
const key=x=>Buffer.from(x).toString('base64');
for(const [name,n,p,m] of [['M11',7920,11,3],['J1',175560,19,2]]){
  const row=rows.find(r=>r.name===name);
  const rels=row.words.map(w=>w.map(j=>String.fromCharCode((j%2?65:97)+(j>>1))).join(''));
  const {id,gens,mul,pow,eq,map}=checkedTuple(name,tuples[name],{[name]:rels});
  assert.equal(gens.length,row.generators);
  const order=x=>{
    let y=x;
    for(let k=1;k<=24;k++){
      if(eq(y,id))return k;
      y=mul(y,x);
    }
    throw Error('element order exceeds cap');
  };
  const G=[id],index=new Map([[key(id),0]]);
  for(const x of G)for(const g of gens){
    const y=mul(x,g),k=key(y);
    if(!index.has(k)){index.set(k,G.length);G.push(y);assert(G.length<=n);}
  }
  assert.equal(G.length,n);
  const a=order(gens[0]),b=order(gens[1]);
  const A=[],B=[],I=[];
  for(const x of G){
    if(eq(x,id))continue;
    if(eq(mul(x,x),id))I.push(x);
    if(a===2){if(I.at(-1)===x)A.push(x);}else if(order(x)===a)A.push(x);
    if(b===3){if(eq(mul(mul(x,x),x),id))B.push(x);}else if(order(x)===b)B.push(x);
  }
  const conj=x=>{
    const Q=[x],S=new Set([key(x)]);
    for(const t of Q)for(const [g,h] of [[map.a,map.A],[map.b,map.B]]){
      const y=mul(mul(g,t),h),k=key(y);
      if(!S.has(k)){S.add(k);Q.push(y);}
    }
    return S;
  };
  assert.equal(conj(I[0]).size,I.length);
  const sample=['ab','aB','aab','abb','ababB','abAB'];
  const val=(w,M)=>[...w].reduce((x,c)=>mul(x,M[c]),id);
  const orders=sample.map(w=>order(val(w,map)));
  const done=new Set(),counts=[];
  for(const x of A)if(!done.has(key(x))){
    const S=conj(x);for(const v of S)done.add(v);
    let good=0;
    for(const y of B){
      const M={a:x,A:pow(x,a-1),b:y,B:pow(y,b-1)};
      if(rels.every(w=>eq(val(w,M),id))&&sample.every((w,j)=>order(val(w,M))===orders[j]))good++;
    }
    counts.push([S.size,good]);
  }
  const total=counts.reduce((s,[u,v])=>s+u*v,0);
  console.log(name,'generator orders',a,b,'class sizes and valid partners',counts,'total',total);
  assert(total>=n&&total<2*n);
  let witness=null;
  outer:for(let j=0;j<(m===3?I.length:1);j++)for(const t of I){
    const w=[I[0],...(m===3?[I[j]]:[]),t];
    if(order(w.reduce(mul))===p){witness=w.map(v=>index.get(key(v)));break outer;}
  }
  assert(witness);
  let ord=1;for(let k=2%p;k!==1;k=(k*2)%p)ord++;
  assert.equal(ord,p===11?10:18);
  console.log(name,'involutions',I.length,'indices giving order',p,witness,'rank lower bound',Math.ceil(ord/m));
  if(name==='M11'){
    const J=I.filter(x=>eq(mul(I[0],x),mul(x,I[0])));
    for(const x of J)if(!eq(x,I[0]))for(const y of J)if(eq(mul(x,y),mul(y,x)))
      assert([I[0],x,mul(I[0],x)].some(z=>eq(z,y)));
    const L=G.filter(x=>order(x)===3),u=L[0];
    assert(L.some(t=>eq(mul(t,u),mul(u,t))&&!eq(t,u)&&!eq(t,mul(u,u))));
  }
}
