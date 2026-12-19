// Finite matrix certificates for the v2 integral exceptional rows.
// The universal checks are integer matrix calculations with stated reductions mod 2.
// The last test uses small binary fields.
import assert from 'node:assert/strict';
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const range=n=>seq(n,i=>i);
const eye=n=>seq(n,i=>seq(n,j=>+(i===j)));
const zero=n=>seq(n,()=>new Array(n).fill(0));
const add=(A,B,t=1)=>A.map((r,i)=>r.map((x,j)=>x+t*B[i][j]));
const eq=(A,B)=>A.every((r,i)=>r.every((x,j)=>x===B[i][j]));
const equal=(A,B)=>assert(eq(A,B));
const mod2=A=>A.map(r=>r.map(x=>x&1));
function mul(A,B) {
  const n=A.length,C=zero(n);
  // n <= 248, so an inner product of bounded entries stays below 2^53.
  assert(n<=248);
  for(const M of [A,B])assert(M.every(r=>r.every(x=>Number.isSafeInteger(x)&&Math.abs(x)<1000000)));
  for(let i=0;i<n;i++)for(let k=0;k<n;k++)if(A[i][k]) {
    const c=C[i],b=B[k],v=A[i][k];
    for(let j=0;j<n;j++)c[j]+=v*b[j];
  }
  assert(C.every(r=>r.every(x=>Number.isSafeInteger(x)&&Math.abs(x)<1000000)));
  return C;
}
const times=(...A)=>A.reduce(mul);
const power=(A,n)=>n===0?eye(A.length):mul(power(A,n-1),A);
const commute=(A,B)=>equal(mul(A,B),mul(B,A));
const conjugate=(word,M)=>times(word[0],M,word[1]);
function close(seeds,move,n){
  const vals=new Map(seeds.map(x=>[x.join(),x]));
  for(const x of vals.values())for(const i of range(n)){
    const y=move(x,i);if(!vals.has(y.join()))vals.set(y.join(),y);
  }
  return [...vals.values()];
}
function cartan(code) {
  const r=+code.at(-1), C=zero(r);
  for(const i of range(r))C[i][i]=2;
  const edges=code[0]==='E'?['02','13','23','34','45','56','67']:
    code==='D4'?['02','12','23']:code==='F4'?['01','12','23']:['01'];
  for(const [a,b] of edges)if(+b<r)C[a][b]=C[b][a]=-1;
  if(code==='F4')C[1][2]=-2;
  if(code==='G2')C[1][0]=-3;
  return C;
}
function model(name) {
  const code=name.endsWith('t')?name.slice(0,-1):name;
  const C=cartan(code),n=C.length,basis=eye(n);
  const adj=['E8','F4','G2'].includes(code);
  const weight=x=>seq(n,i=>x.reduce((s,v,j)=>s+v*C[j][i],0));
  const roots=adj?close(basis,(v,i)=>v.map((x,j)=>x-(j===i?weight(v)[i]:0)),n):[];
  const W=adj?null:close((code==='D4'?[3,1,0]:[code==='E7'?6:0]).map(i=>basis[i]),
                       (w,i)=>w.map((x,j)=>x-w[i]*C[i][j]),n);
  const labels=adj?[...range(n).map(i=>'u'+i),...roots.map(r=>r.join())]:
     W.map(v=>v.join()).concat(name==='E6t'?W.map(v=>v.map(x=>-x).join()):[]);
  const d=labels.length;
  assert.equal(d,({E6:27,E7:56,E8:248,F4:52,G2:14,E6t:54,D4t:24})[name]);
  const idx=new Map(labels.map((x,i)=>[x,i]));
  const weights=adj?range(n).map(()=>range(n).map(()=>0)).concat(roots.map(weight)):
     labels.map(x=>x.split(',').map(Number));
  const I=eye(d);
  function letter(i,s) {
    const A=zero(d);
    if(adj){
      for(const j of range(n))A[idx.get(basis[i].map(a=>a*s).join())][j]=Math.abs(C[i][j]);
      for(const x of roots) {
        const j=idx.get(x.join()), shift=v=>x.map((a,k)=>a+(i===k?s*v:0)).join();
        if(x.every((a,k)=>a===-s*basis[i][k]))A[i][j]=1;
        else if(idx.has(shift(1))){
          let coeff=1;while(idx.has(shift(-coeff)))coeff++;
          A[idx.get(shift(1))][j]=coeff;
        }
      }
    } else for(let j=0;j<d;j++)if(weights[j][i]===-s){
      const to=idx.get(weights[j].map((x,k)=>x+s*C[i][k]).join());
      assert(to!==undefined);
      A[to][j]=name==='E6t'&&j>=27?-1:1;
    }
    const coef=[I,A];
    for(let k=2;k<=5;k++){
      const B=mul(coef[k-1],A).map(row=>row.map(v=>v/k));
      assert(B.every(row=>row.every(Number.isInteger)));
      if(eq(B,zero(d)))break;
      coef.push(B);
    }
    equal(mul(coef.at(-1),A),zero(d));
    return coef;
  }
  const evalAt=(coef,t)=>coef.slice(1).reduce((A,M,i)=>add(A,M,t**(i+1)),I);
  const nodes=range(n).map(i=>{
    const p=letter(i,1),m=letter(i,-1);
    const x=evalAt(p,1),xi=evalAt(p,-1),y=evalAt(m,1),yi=evalAt(m,-1);
    equal(mul(x,xi),I);equal(mul(y,yi),I);
    const w=times(x,yi,x),wi=times(xi,y,xi),h=power(w,2);
    equal(mul(w,wi),I);equal(h,weights.map((v,j)=>I[j].map(z=>z*(-1)**v[i])));
    return {p,m,x,y,xi,yi,w,wi,h};
  });
  let graph=null;
  if(name.endsWith('t')){
    const perm=code==='D4'?[3,0,2,1]:[5,1,4,3,2,0]; // 3 -> 1 -> 0 -> 3
    const g=zero(d);
    weights.forEach((v,j)=>{
      const a=range(n);v.forEach((val,i)=>a[perm[i]]=val);
      const to=idx.get(a.join());assert(to!==undefined);
      g[to][j]=code==='D4'?1:(-1)**(v[1]+v[2]+v[3]+v[4]);
    });
    equal(power(g,code==='D4'?3:2),I);
    for(const i of range(n))for(const key of ['x','y','h'])equal(mul(g,nodes[i][key]),mul(nodes[perm[i]][key],g));
    graph=g;
  }
  return {name,I,nodes,graph,d,C,weights};
}
const pair=X=>[X.w,X.wi];
function transport(node,reflections,word){
  let p=node.p,m=node.m,w=node.w,wi=node.wi;
  for(const i of word){
    p=p.map(x=>conjugate(reflections[i],x));m=m.map(x=>conjugate(reflections[i],x));
    w=conjugate(reflections[i],w);wi=conjugate(reflections[i],wi);
  }
  return {p,m,w,wi,x:p.reduce((a,b)=>add(a,b)),y:m.reduce((a,b)=>add(a,b))};
}
function commuteGroups(items,signs=true) {
  const parts=u=>signs?[...u.p.slice(1),...u.m.slice(1)]:u.p.slice(1);
  for(const a of items)for(const b of items)if(a!==b)
    for(const p of parts(a))for(const r of parts(b))commute(p,r);
}
function rotations(I,items){
  commuteGroups(items);
  for(const u of items){
    const R=mod2(mul(u.x,u.y)),w=mod2(u.w);
    equal(mod2(power(R,3)),I);assert(!eq(R,I));
    equal(mod2(power(w,2)),I);
    equal(mod2(times(w,R,w)),mod2(power(R,2)));
  }
}
function inverted(h,nodes){
  for(const N of nodes)for(const line of [N.p,N.m])line.forEach((A,i)=>{
    equal(times(h,A,h),A.map(row=>row.map(x=>x*(-1)**i)));
  });
}
function isolated(I,items){
  let products=[{M:I,exp:[]}];
  for(const g of items)products=products.flatMap(({M,exp})=>g.p.map((B,k)=>({M:mul(M,B),exp:[...exp,k]})));
  const seen=range(items.length).map(()=>false), entries=[];
  for(let i=0;i<I.length;i++)for(let j=0;j<I.length;j++){
    const terms=products.slice(1).filter(z=>z.M[i][j]);
    if(terms.length!==1)continue;
    const {M,exp}=terms[0];
    if(exp.reduce((s,a)=>s+a,0)!==1||![1,2].includes(Math.abs(M[i][j])))continue;
    const k=exp.indexOf(1);
    if(!seen[k]){seen[k]=true;entries[k]=[i,j,M[i][j]];}
  }
  assert(seen.every(Boolean));return entries;
}
for(const name of ['E6','E7','E8']) {
  const {I,nodes,d}=model(name),J=[0,1,5],K=[2,3,4];
  const items=J.map(i=>nodes[i]);rotations(I,items);
  for(const i of range(3)){
    const h=nodes[K[i]].h;
    inverted(h,[items[i]]);inverted(items[i].h,[nodes[K[i]]]);
    for(const j of range(3))if(i!==j)commute(h,items[j].x);
  }
  for(const [u,v] of [[0,2],[2,3],[3,1],[3,4],[4,5]])equal(mod2(power(mul(nodes[u].w,nodes[v].w),3)),I);
  console.log(name,d,'commuting nodes and signs verified');
}
for(const name of ['F4','E6t']){
  const {I,nodes,graph,d}=model(name);
  const a=name==='F4'?nodes[0]:nodes[1],b=name==='F4'?nodes[1]:nodes[3];
  const pairProd=(i,j)=>[mul(nodes[i].w,nodes[j].w),mul(nodes[j].wi,nodes[i].wi)];
  const refs=name==='F4'?nodes.map(pair):[pair(a),pair(b),pairProd(2,4),pairProd(0,5)];
  if(graph)for(const [s] of refs)commute(s,graph);
  const take=word=>transport(a,refs,word);
  const odd=['','1','12','121'].map(take);
  const even=['1','12','123'].map(take);
  commuteGroups(odd,false);inverted(b.h,odd);inverted(a.h,[b]);
  rotations(I,even);
  console.log(name,d,'isolated coordinates',isolated(I,odd),'and three rotation groups verified');
}
{
  const {I,nodes}=model('G2'),refs=nodes.map(pair);
  const roots=[transport(nodes[0],refs,'10'),transport(nodes[1],refs,'0'),transport(nodes[1],refs,'01')];
  commuteGroups(roots,false);
  inverted(nodes[0].h,[nodes[1]]);inverted(nodes[1].h,[nodes[0]]);
  const signs=roots.map(r=>nodes.map(a=>{
    if(eq(mul(a.h,r.x),mul(r.x,a.h)))return 0;
    inverted(a.h,[r]);return 1;
  }).join(''));
  assert.deepEqual(signs,['10','11','01']);
  console.log('G2 signs',signs,'isolated coordinates',isolated(I,roots));
}
{
  const {I,nodes}=model('D4t'),items=[nodes[3],nodes[1],nodes[0]];
  commuteGroups(items);
  console.log('Triality legs isolated coordinates',isolated(I,items));
}

// Additional integral checks and characteristic-two Weyl actions in rank two.
function rootData(code){
  const {I,nodes,graph,C,weights}=model(code),r=C.length;
  const pairW=nodes.map(pair),coefs=nodes.map(a=>a.p);
  const reflect=(v,i)=>v.map((x,k)=>x-(k===i?v.reduce((z,a,j)=>z+a*C[j][i],0):0));
  const reflectWeight=(v,i)=>v.map((a,k)=>a-v[i]*C[i][k]);
  const lin=(A,t)=>A.map(row=>row.map(x=>t*x));
  const evalAt=(p,t)=>p.slice(1).reduce((M,A,k)=>add(M,A,t**(k+1)),I);
  const pi=code==='D4t'?[3,0,2,1]:[0,1];
  const graphAct=v=>{let w=Array(v.length);v.forEach((x,i)=>w[pi[i]]=x);return w;};
  const key=v=>v.join(',');
  const nz=weights.filter(v=>v.some(x=>x!==0));
  assert.equal(nz.length,new Set(nz.map(key)).size);
  const h=r===2?[3,5]:[3,3,5,3];
  for(const row of C)assert.equal(row.reduce((s,x,j)=>s+x*h[j],0),1);
  for(const i of range(r)) {
    const {p,m,w}=nodes[i],A=p[1],B=m[1];
    equal(add(mul(A,B),mul(B,A),-1),weights.map((v,j)=>I[j].map(x=>x*v[i])));
    for(const j of range(I.length))for(const k of range(I.length))if(w[j][k])
      assert.deepEqual(weights[j],reflectWeight(weights[k],i));
  }
  const data=new Map(eye(r).map((v,i)=>[key(v),{v,p:coefs[i]}]));
  for(const {v,p} of data.values())for(const i of range(r)){
    const t=reflect(v,i),y=p.map(A=>conjugate(pairW[i],A)),old=data.get(key(t));
    if(!old)data.set(key(t),{v:t,p:y});
    else {
      const sign=eq(old.p[1],y[1])?1:-1;
      assert.equal(y.length,old.p.length);
      y.forEach((A,k)=>equal(A,lin(old.p[k],sign**k)));
    }
  }
  const roots=[...data.values()];
  assert.equal(roots.length,r===2?12:24);
  for(const a of roots) {
    const wt=seq(r,j=>a.v.reduce((s,x,i)=>s+x*C[i][j],0));
    for(const k of range(a.p.length)){
      const A=a.p[k];
      for(const i of range(I.length))for(const j of range(I.length))if(A[i][j]) {
        for(const l of range(r))assert(weights[i][l]-weights[j][l]===k*wt[l]);
        if(k===1&&Math.abs(A[i][j])===1&&!a.pivot)a.pivot=[i,j,A[i][j]];
      }
    }
    assert(a.pivot);
    a.x=evalAt(a.p,1);a.xi=evalAt(a.p,-1);
    equal(mul(a.x,a.xi),I);
    if(graph)equal(mod2(mul(graph,a.p[1])),mod2(mul(data.get(key(graphAct(a.v))).p[1],graph)));
  }
  for(const i of range(r)) {
    const a=data.get(key(eye(r)[i].map(z=>-z))),y=nodes[i].m;
    const s=eq(a.p[1],y[1])?1:-1;
    a.p.forEach((A,k)=>equal(A,lin(y[k],s**k)));
  }
  const positive=v=>v.every(x=>x>=0),comms=new Map();
  let checked=0;
  for(const a of roots)for(const b of roots) {
    if(a===b||a.v.every((x,i)=>x===-b.v[i]))continue;
    let M=times(a.x,b.x,a.xi,b.xi);
    const acc=[];
    for(let total=2;total<=8;total++)for(let i=1;i<total;i++) {
      const j=total-i;
      const v=a.v.map((x,k)=>i*x+j*b.v[k]),t=data.get(key(v));if(!t)continue;
      const [u,w,s]=t.pivot,c=M[u][w]*s;
      if(!c)continue;
      assert(Math.abs(c)<=8);
      acc.push([key(v),i,j,c]);M=mul(evalAt(t.p,-c),M);
    }
    equal(M,I);checked++;
    comms.set(key(a.v)+';'+key(b.v),acc);
  }
  const index=v=>roots.findIndex(t=>key(t.v)===key(v));
  for(const {v} of roots) {
    assert(positive(v)||positive(v.map(x=>-x)));
    if(positive(v))for(const i of range(r))
      assert.equal(positive(reflect(v,i)),key(v)!==key(eye(r)[i]));
  }
  const W=new Map([[key(range(roots.length)),{s:range(roots.length),M:I}]]);
  const times2=(A,B)=>mod2(mul(A,B));
  for(const {s,M} of W.values())for(const i of range(r)){
    const t=s.map(j=>index(reflect(roots[j].v,i))),w=times2(nodes[i].w,M);
    const z=W.get(key(t));if(z)equal(z.M,w);else W.set(key(t),{s:t,M:w});
  }
  assert.equal(W.size,r===2?12:192);
  for(const {s,M} of W.values()){
    const inverts=s.filter((j,i)=>positive(roots[i].v)&&!positive(roots[j].v));
    assert.equal(inverts.length===0,eq(M,I));
  }
  assert([...W.values()].some(({s})=>s.every((j,i)=>key(roots[j].v)===key(roots[i].v.map(x=>-x)))));
  const permG=roots.map(a=>index(graphAct(a.v)));
  const fixed=[...W.values()].filter(({s})=>s.every((v,i)=>permG[v]===s[permG[i]]));
  assert.equal(fixed.length,12);
  const simple=r===2?[[0],[1]]:[[0,1,3],[2]];
  const gens=simple.map(indices=>indices.reduce((M,i)=>times2(M,nodes[i].w),I));
  const fixedGrp=[I];
  for(const A of fixedGrp)for(const B of gens){
    const z=times2(A,B);if(!fixedGrp.some(Y=>eq(Y,z)))fixedGrp.push(z);
  }
  assert.equal(fixedGrp.length,12);assert(fixedGrp.every(A=>fixed.some(w=>eq(A,w.M))));
  if(graph)for(const a of roots) {
    const b=data.get(key(graphAct(a.v)));
    if(a!==b)commute(a.x,b.x);
  }
  const labels=r===2?[[1,0],[0,1],[1,1],[2,1],[3,1],[3,2]]:
    [[0,0,0,1],[0,0,1,0],[0,0,1,1],[1,0,1,1],[1,1,1,1],[1,1,2,1]];
  const orb=labels.map(v=>[...new Set([v,graphAct(v),graphAct(graphAct(v))].map(key))]);
  const tag='ABCDEF';
  assert.deepEqual(new Set(orb.flat()),new Set(roots.filter(a=>positive(a.v)).map(a=>key(a.v))));
  const rel=[];
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++){
    const terms=[];
    for(const [e,x] of orb[i].entries())for(const [f,y] of orb[j].entries()){
      for(const [v,k,l,c] of comms.get(x+';'+y)) {
        if(c%2===0)continue;
        const h=orb.findIndex(O=>O.includes(v)),g=orb[h].indexOf(v);
        terms.push(tag[h]+g+'<-'+e+','+f+'^'+k+','+l);
      }
    }
    if(terms.length)rel.push(tag[i]+tag[j]+' '+terms.join(' '));
  }
  for(let i=0;i<2;i++) {
    const out=labels.map(v=>{
      const z=simple[i].reduce((u,j)=>reflect(u,j),v);
      const neg=!positive(z),t=neg?z.map(a=>-a):z;
      return (neg?'-':'')+tag[orb.findIndex(O=>O.includes(key(t)))];
    });
    assert.deepEqual(out,i===0?['-A','E','D','C','B','F']:['C','-B','A','D','F','E']);
  }
  console.log(code,'ordered pair checks, Weyl and fixed Weyl orders',checked,W.size,fixed.length);
  console.log(rel);
  smallSylow(code,I,data,orb,gens);
}
rootData('G2');rootData('D4t');

// Exhaustive Sylow checks at q = 4 for G2 and q = 2 for triality.
function smallSylow(code,I,data,orb,gens){
  const q=code==='G2'?4:2,n=q===4?4:8,d=I.length;
  const products=seq(n,a=>seq(n,b=>{
    let v=0;
    for(let x=a,y=b;y;y>>=1){
      if(y&1)v^=x;
      x<<=1;if(x&n)x^=n===4?7:11;
    }
    return v;
  }));
  const pow=(a,k)=>k?products[a][pow(a,k-1)]:1;
  for(const a of range(n))assert.equal(pow(a,n),a);
  function times(A,B) {
    const M=zero(d);
    for(let i=0;i<d;i++)for(let j=0;j<d;j++)if(A[i][j]){
      const p=products[A[i][j]],row=M[i],v=B[j];
      for(let k=0;k<d;k++)row[k]^=p[v[k]];
    }
    return M;
  }
  const key=M=>M.map(row=>String.fromCharCode(...row)).join('');
  const commutes=(A,B)=>eq(times(A,B),times(B,A));
  const lines=orb.map(O=>seq(O.length===3?n:q,t=>{
    let M=I;
    for(const v of O){
      const z=data.get(v).p;
      const letter=seq(d,i=>seq(d,j=>z.reduce((s,A,k)=>s^((A[i][j]&1)?pow(t,k):0),0)));
      equal(times(letter,letter),I);
      M=times(M,letter);t=pow(t,q);
    }
    equal(times(M,M),I);return M;
  }));
  const product=lists=>lists.reduce((L,K)=>L.flatMap(a=>K.map(b=>times(a,b))),[I]);
  const toSet=L=>new Set(L.map(key));
  const P=product(lines),D=product(lines.slice(2)),Dset=toSet(D);
  assert.equal(toSet(P).size,4096);assert.equal(Dset.size,256);
  const basis=lists=>lists.flatMap(L=>L.filter((_,j)=>j&&!(j&(j-1))));
  const A=basis(lines),B=basis(lines.slice(2));
  const zp=toSet(P.filter(a=>A.every(b=>commutes(a,b))));
  const zd=toSet(D.filter(a=>B.every(b=>commutes(a,b))));
  assert.deepEqual(zp,toSet(lines[5]));assert.deepEqual(zd,toSet(product(lines.slice(4))));
  const comms=A.flatMap(a=>A.map(b=>{const z=times(a,b);return times(z,z);}));
  const generated=[I],seen=toSet(generated);
  for(const x of generated)for(const y of comms){
    const z=times(x,y),j=key(z);
    assert(Dset.has(j));
    if(!seen.has(j)){seen.add(j);generated.push(z);}
  }
  assert.deepEqual(seen,Dset);
  for(const a of A)for(const b of B)assert(Dset.has(key(times(times(a,b),a))));
  for(const [w,items,C] of [[gens[0],lines[5],zp],[gens[1],product(lines.slice(4)),zd]])
    for(const b of items)assert(C.has(key(times(times(w,b),w))));
  console.log(code,'q',q,'|U|, |U-derived| and center orders',P.length,seen.size,zp.size,zd.size);
}
