// Independent quadratic and Hermitian incidence checks for Recognition.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
function field(r){
  const polynomial={2:3,4:7,8:11,16:19,64:67,256:283}[r];
  const M=list(r,x=>list(r,b=>{
    let n=0,a=x;
    for(;b;b>>=1){
      if(b&1)n^=a;
      a<<=1;if(a&r)a^=polynomial;
    }
    return n;
  }));
  const inv=M.map(row=>row.indexOf(1));
  assert(inv.slice(1).every(x=>x>0));
  return {mul:(a,b)=>M[a][b],inv,power(a,e){
    let n=1;for(;e;e>>=1,a=M[a][a])if(e&1)n=M[n][a];return n;
  }};
}
function geometry(kind,d,q,all=true){
  const linear=kind==="SL",symp=kind==="Sp",unitary=kind==="SU";
  const orth=kind[0]==="O",minus=kind==="O-";
  const h=linear?d:minus?3:Math.floor(d/2),r=unitary?q*q:q;
  const {mul,inv,power}=field(r);
  const bar=list(r,x=>unitary?power(x,q):x);
  const ns=minus?list(q).find(c=>list(q).every(x=>(mul(x,x)^x^c)!==0)):0;
  const e=i=>list(d,j=>Number(j===i));
  function pair(v,w){
    if(linear)return 0;
    let t=0;
    for(let i=0;i<h;i++)t^=mul(bar[v[i]],w[h+i])^mul(bar[v[h+i]],w[i]);
    if(unitary&&d%2)t^=mul(bar[v[2*h]],w[2*h]);
    if(minus)t^=mul(v[6],w[7])^mul(v[7],w[6]);
    return t;
  }
  function norm(v){
    if(!orth)return pair(v,v);
    let t=0;
    for(let i=0;i<h;i++)t^=mul(v[i],v[h+i]);
    if(minus)t^=mul(v[6],v[6])^mul(v[6],v[7])^mul(ns,mul(v[7],v[7]));
    return t;
  }
  const swap=(i,j)=>v=>{
    const w=v.slice();[w[i],w[j]]=[w[j],w[i]];
    if(!linear)[w[h+i],w[h+j]]=[w[h+j],w[h+i]];
    return w;
  };
  const s=swap(0,1),t=h>=3?swap(1,2):null;
  const u=linear?null:v=>{
    const w=v.slice();[w[1],w[h+1]]=[w[h+1],w[1]];
    if(orth)[w[2],w[h+2]]=[w[h+2],w[2]];
    return w;
  };
  for(const f of [s,t,u].filter(Boolean))for(let i=0;i<d;i++){
    assert.deepEqual(f(f(e(i))),e(i));
    assert.equal(norm(f(e(i))),norm(e(i)));
    for(let j=0;j<d;j++)assert.equal(pair(f(e(i)),f(e(j))),pair(e(i),e(j)));
  }
  for(const [f,indices] of [[t,[0,1,2]],[u,[0,1,h,h+1]]])if(f){
    let pt=e(0);
    for(const i of indices){assert.deepEqual(pt,e(i));pt=s(f(pt))}
    for(let i=0;i<d;i++){
      let v=e(i);for(const _ of indices)v=s(f(v));assert.deepEqual(v,e(i));
    }
  }
  const label=kind+d+"("+q+")";
  if(!all){console.log(label,"word and pairing tests");return}
  const code=v=>v.reduce((a,b)=>a*r+b,0);
  const project=v=>{const c=inv[v.find(x=>x!==0)];return v.map(x=>mul(c,x))};
  const pts=[];
  for(let i=0;i<d;i++)for(let z=0;z<r**(d-1-i);z++){
    const v=e(i);let a=z;for(let j=i+1;j<d;j++){v[j]=a%r;a=Math.floor(a/r)}
    if(!norm(v))pts.push(v);
  }
  const n=pts.length, index=new Map(pts.map((v,i)=>[code(v),i]));
  const expected=linear||symp?(q**d-1)/(q-1):unitary?
    (q**d-(-1)**d)*(q**(d-1)-(-1)**(d-1))/(q*q-1):
    (q**4-(minus?-1:1))*(q**3+(minus?-1:1))/(q-1);
  assert.equal(n,expected);
  const adj=list(n,()=>new Uint8Array(n)), lines=[], selected=new Set();
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)if(!pair(pts[i],pts[j])){
    adj[i][j]=adj[j][i]=1;
    if(selected.has(i*n+j))continue;
    const L=[j];
    for(let a=0;a<r;a++){
      const v=project(pts[i].map((x,k)=>x^mul(a,pts[j][k])));
      const id=index.get(code(v));assert.notEqual(id,undefined);L.push(id);
    }
    assert.equal(new Set(L).size,r+1);
    for(const x of L)for(const y of L)if(x<y){
      assert(!selected.has(x*n+y));selected.add(x*n+y);
      assert.equal(pair(pts[x],pts[y]),0);
    }
    lines.push(L);
  }
  // For every point and every line check the pentagon shortcut.
  for(let i=0;i<n;i++)for(const L of lines){
    let count=0;for(const x of L)if(x===i||adj[i][x])count++;
    assert(count===1||count===L.length);
  }
  const degree=adj[0].reduce((x,y)=>x+y,0),common=[null,null];
  for(let i=0;i<n;i++){
    assert.equal(adj[i].reduce((x,y)=>x+y,0),degree);
    for(let j=i+1;j<n;j++){
      const type=adj[i][j];let count=0;
      for(let k=0;k<n;k++)count+=adj[i][k]&adj[j][k];
      if(common[type]===null)common[type]=count;else assert.equal(common[type],count);
      if(!type)assert(count>0);
      if(type&&!linear)assert(n-2*degree+count>0);
    }
  }
  assert.equal(common[1]===r-1,h===2);
  assert.equal(n*degree,lines.length*r*(r+1));
  console.log(label,"points",n,"lines",lines.length,"degree",degree,
    "common neighbors",common,"point-line pairs",n*lines.length);
}
for(const a of [["SL",4,4],["SL",6,2],["SL",7,2],["Sp",6,4],["Sp",8,2],
  ["SU",5,2],["SU",6,2],["O+",8,2],["O-",8,2],["SL",4,8,false],
  ["Sp",6,8,false],["SU",5,8,false],["SU",5,16,false],["O-",8,4,false]])geometry(...a);

// Verify the local-to-global hypotheses in the small test groups SL3(2), SL4(2).
// The negative twist in dimension three preserves the overlap and spoils the braid.
function small(d){
  const n=1<<d, encode=v=>v.reduceRight((a,b)=>a*n+b,0);
  const e=list(d,i=>1<<i), I=encode(e);
  function act(a,x){let y=0;for(;x;x>>=1,a>>=d)if(x&1)y^=a&(n-1);return y}
  const mul=(a,b)=>encode(e.map(x=>act(a,act(b,x))));
  const swap=(i,j)=>{let a=e.slice();[a[i],a[j]]=[a[j],a[i]];return encode(a)};
  const s=swap(0,1),t=swap(1,2);
  const gen=gs=>{const D=new Set([I]);for(const x of D)for(const y of gs)D.add(mul(x,y));return D};
  const gens=[];
  for(let i=0;i<d;i++)for(let j=0;j<d;j++)if(i!==j){
    const a=e.slice();a[i]^=a[j];gens.push(encode(a));
  }
  const K=gen(gens),P1=a=>act(a,1)===1,P2=a=>act(a,1)<4&&act(a,2)<4;
  assert.equal(K.size,d===4?20160:168);
  const ps=[P1,P2,a=>P1(a)&&P2(a)],sizes=[];
  for(const test of ps){
    const P=[...K].filter(test),D=gen(gens.filter(test));assert.equal(P.length,D.size);
    assert(P.every(x=>D.has(x)));sizes.push(P.length);
  }
  assert.equal(gen(gens.filter(a=>P1(a)||P2(a))).size,K.size);
  const cube=a=>mul(mul(a,a),a);
  assert.equal(cube(mul(s,t)),I);
  if(d===3){
    const z=encode([1,2,5]),twist=x=>mul(mul(z,x),z);
    for(const x of K)if(P1(x)&&P2(x))assert.equal(twist(x),x);
    assert.notEqual(cube(mul(twist(s),t)),I);
    assert.equal(gen([...gens.filter(P1),...gens.filter(P2).map(twist)]).size,K.size);
    console.log("Twisted SL3(2) maps agree on the overlap and generate, but fail the braid.");
  }
  console.log("SL"+d+"(2)","order",K.size,"local and overlap orders",sizes);
}
small(3);small(4);
