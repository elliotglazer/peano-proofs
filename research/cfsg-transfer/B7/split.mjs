// Independent checks of the three local matrix systems in Split.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
function field(q){
  const poly={4:7,8:11}[q];
  const table=list(q,x=>list(q,b=>{
    let t=0,a=x;
    for(;b;b>>=1){if(b&1)t^=a;a<<=1;if(a&q)a^=poly}return t;
  }));
  return {m:(a,b)=>table[a][b],trace:a=>table[a][a]^a};
}
function run(kind,q){
  const {m,trace}=field(q);
  const lin=kind==="SL",orth=kind==="O-",d=lin?4:orth?8:6,p=q-1;
  const Z=()=>new Array(d).fill(0),e=i=>list(d,j=>Number(i===j));
  const add=(x,y)=>x.map((a,i)=>a^y[i]),scale=(a,x)=>x.map(b=>m(a,b));
  const sum=(...xs)=>xs.reduce(add,Z());
  const V=list(d,e),I=V;
  const c=list(q).find(t=>list(q).every(a=>trace(a)!==t));
  const plane=(a,b)=>sum(scale(a,e(6)),scale(b,e(7)));
  const norm=x=>{
    let a=m(x[0],x[3])^m(x[1],x[4])^m(x[2],x[5]);
    if(orth)a^=m(x[6],x[6])^m(x[6],x[7])^m(c,m(x[7],x[7]));
    return a;
  };
  const pair=(x,y)=>norm(add(x,y))^norm(x)^norm(y);
  const eq=(x,y)=>x.every((a,i)=>a===y[i]);
  // Matrices as their vector columns.
  const act=(A,x)=>A.reduce((t,v,i)=>x[i]?add(t,scale(x[i],v)):t,Z());
  const mul=(A,B)=>B.map(v=>act(A,v));
  const key=A=>A.flat().join("");
  const eqm=(A,B)=>A.every((v,i)=>eq(v,B[i]));
  const invCheck=(A,B)=>assert(eqm(mul(A,B),I)&&eqm(mul(B,A),I));
  const check=A=>{
    if(!lin)for(let i=0;i<d;i++){
      if(orth)assert.equal(norm(A[i]),norm(V[i]));
      for(let j=0;j<d;j++)assert.equal(pair(A[i],A[j]),pair(V[i],V[j]));
    }
  };
  const vecs=list(p**3,x=>[x%p,Math.floor(x/p)%p,Math.floor(x/p/p)]);
  const val=(v,w)=>v.reduce((t,x,i)=>(t+x*w[i]+3*p)%p,0);
  const planeKey=w=>vecs.filter(v=>!val(v,w)).map(x=>x.join("")).join("/");
  const Wts=[...list(3,i=>e(i).slice(0,3)),...list(3,i=>e(i).slice(0,3).map(x=>-x))];
  if(lin)Wts[3]=[-1,-1,-1];
  if(orth)Wts.push([0,0,0],[0,0,0]);
  const weights=(i,j,s=1)=>Wts[i].map((a,k)=>a+s*Wts[j][k]);
  const pow=a=>{let t=1;for(let i=0;i<a;i++)t=m(t,2);return t};
  assert.equal(new Set(list(p,pow)).size,p);
  const torus=vecs.map(v=>V.map((x,i)=>scale(pow(val(v,Wts[i])),x)));
  const roots=[],positive=[],simple=[],layers=[[],[],[]],wtPlane=new Set();
  function root(w,A,k,isSimple){
    const id=roots.length;
    const mats=A.map(f=>V.map(f));
    assert(eqm(mats[0],I));
    const set=new Set(mats.map(key));assert.equal(set.size,mats.length);
    for(const a of mats){check(a);invCheck(a,a)}
    const actual=vecs.filter((v,i)=>eqm(mul(torus[i],mats[1]),mul(mats[1],torus[i])));
    assert.equal(actual.length,p*p);
    assert.equal(planeKey(w),actual.map(x=>x.join("")).join("/"));
    roots.push({w,mats,set,plane:planeKey(w),k,actual});wtPlane.add(planeKey(w));
    if(k>=0){positive.push(id);layers[k].push(id)}
    if(isSimple)simple[k]=id;
  }
  if(lin){
    for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i!==j)
      root(weights(i,j,-1),list(q,t=>x=>add(x,scale(m(t,x[j]),V[i]))),i<j?i:-1,j===i+1);
  }else{
    for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)if(i%3!==j%3){
      const k=i<3&&i<j%3?i:-1;
      root(weights(i,j),list(q,t=>x=>sum(x,scale(m(t,pair(V[i],x)),V[j]),
        scale(m(t,pair(V[j],x)),V[i]))),k,i<2&&j===i+4);
    }
    for(let i=0;i<6;i++){
      const ops=orth?list(q*q,t=>{
        const a=plane(t%q,Math.floor(t/q));
        return x=>sum(x,scale(pair(V[i],x),a),
          scale(pair(a,x)^m(norm(a),pair(V[i],x)),V[i]));
      }):list(q,t=>x=>add(x,scale(m(t,pair(V[i],x)),V[i])));
      root(Wts[i],ops,i<3?i:-1,i===2);
    }
  }
  assert.equal(positive.length,lin?6:9);
  assert.equal(roots.length,2*positive.length);assert.equal(wtPlane.size,positive.length);
  const planes=new Map();
  for(const v of vecs.slice(1))planes.set(planeKey(v),v);
  assert.equal(planes.size,p*p+p+1);
  // Compute the weight-space collisions on each plane independently.
  for(const [U,w] of planes){
    const test=vecs.filter(v=>!val(v,w));
    const dict=new Map();
    for(let i=0;i<d;i++){
      const a=test.map(x=>val(x,Wts[i])).join("");
      dict.set(a,(dict.get(a)??0)+1);
    }
    const collision=dict.size<(orth?d-1:d);
    assert.equal(collision,wtPlane.has(U));
    if(collision){
      const big=[...dict.values()].filter(x=>x>1).sort().join();
      if(lin)assert.equal(big,"2");
      else if(orth)assert(["2,2,2","4"].includes(big));
      else assert(["2,2","2"].includes(big));
    }
  }
  // Check every pair of root groups is covered by a common line.
  for(const X of roots)for(const Y of roots){
    assert(X.actual.some(v=>v.some(Boolean)&&!val(v,Y.w)));
    if(X.k>=0&&X.k===Y.k)for(const a of X.mats)for(const b of Y.mats)
      assert(eqm(mul(a,b),mul(b,a)));
  }
  const swaps=list(3,i=>{
    const a=V.slice();
    if(i<2||lin){
      [a[i],a[i+1]]=[a[i+1],a[i]];
      if(!lin)[a[3+i],a[4+i]]=[a[4+i],a[3+i]];
    }else{
      [a[2],a[5]]=[a[5],a[2]];
      if(orth)a[7]=add(V[6],V[7]);
    }
    invCheck(a,a);check(a);return a;
  });
  const W=[I],used=new Set([key(I)]);
  for(const w of W)for(const s of swaps){
    const v=mul(w,s);if(!used.has(key(v))){W.push(v);used.add(key(v))}
  }
  assert.equal(W.length,lin?24:48);
  const matches=new Map();
  roots.forEach((R,i)=>R.mats.slice(1).forEach(X=>matches.set(key(X),i)));
  function target(s,i){
    const R=roots[i],z=R.mats.slice(1).map(x=>matches.get(key(mul(s,mul(x,s)))));
    assert(z.length&&z.every(x=>x!==undefined&&x===z[0]));
    return z[0];
  }
  let rewrites=0;
  swaps.forEach((s,i)=>{
    const negative=positive.filter(j=>roots[target(s,j)].k<0);
    assert.deepEqual(negative,[simple[i]]);
    const X=roots[simple[i]];
    const E=V[i],project=x=>{const y=x.find(a=>a!==0);return scale(list(q).find(t=>m(t,y)===1),x)};
    for(const x of X.mats){
      const y=mul(s,mul(x,s)),z=project(act(y,E));
      if(eq(z,E)){assert(eqm(y,I));continue}
      const candidates=X.mats.filter(t=>eq(project(act(mul(t,s),E)),z));
      assert.equal(candidates.length,1);
      const rest=mul(s,mul(candidates[0],y));
      assert(eq(project(act(rest,E)),E));rewrites++;
    }
  });
  console.log(kind+d+"("+q+")","planes",planes.size,"root planes",wtPlane.size,
    "Weyl order",W.length,"rank-one nontrivial rewrites",rewrites);
}
for(const q of [4,8])for(const kind of ["SL","Sp","O-"])run(kind,q);
