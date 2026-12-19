// Independent finite checks for Classical.md and LocalRanks.md.
// Vectors of Clifford coefficients and the actual spinor matrices are separate.
import assert from "node:assert/strict";
const range=n=>Array.from({length:n},(_,i)=>i);
const tuples=(n,f)=>range(n).map(f);
const pop=x=>{let t=0;for(;x;x>>=1)t+=x&1;return t};
function field(q){
  if(q===0)return {mul:(a,b)=>a*b,add:(a,b)=>a+b,neg:a=>-a};
  const m=q===2?[[0,0],[0,1]]:[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]];
  return {mul:(a,b)=>m[a][b],add:(a,b)=>a^b,neg:a=>a};
}
function setup(kind,m,q){
  const {mul,add,neg}=field(q), B=kind==="B",d=1<<m,D=2*m+Number(B),h=d>>1;
  const I=tuples(d*d,i=>Number(i%(d+1)===0));
  const Z=()=>new Array(d*d).fill(0);
  const basis=tuples(D,i=>tuples(D,j=>Number(i===j)));
  const trans=A=>tuples(d*d,z=>A[(z%d)*d+Math.floor(z/d)]);
  const product=(A,B)=>{
    const R=Z();
    for(let i=0;i<d;i++)for(let k=0;k<d;k++)if(A[i*d+k])for(let j=0;j<d;j++)
      if(B[k*d+j])R[i*d+j]=add(R[i*d+j],mul(A[i*d+k],B[k*d+j]));
    return R;
  };
  const shift=(A,t,C)=>A.map((x,i)=>add(x,mul(t,C[i])));
  const L=tuples(m,i=>{
    const R=Z(),w=1<<i;
    for(let s=0;s<d;s++)if(!(s&w))R[(s|w)*d+s]=pop(s&(w-1))%2?neg(1):1;
    return R;
  });
  const T=L.map(trans);
  const grade=I.map((v,i)=>v&&pop(Math.floor(i/d))%2?neg(v):v);
  const ops=[...L,...T,...(B?[grade]:[])];
  const C=v=>v.reduce((acc,t,i)=>t?shift(acc,t,ops[i]):acc,Z());
  const polar=(i,j)=>i>=2*m||j>=2*m?(i===j?add(1,1):0):Number(Math.abs(i-j)===m);
  let check=0;
  for(let i=0;i<D;i++)for(let j=0;j<D;j++){
    const l=shift(product(ops[i],ops[j]),1,product(ops[j],ops[i]));
    assert.deepEqual(l,shift(Z(),polar(i,j),I));
    check++;
  }
  const rows=[];
  function insert(A,i,j,sign=1){
    rows.push({A,i,j,sign});
  }
  for(let i=0;i<m-1;i++){
    const U=Z(),a=1<<i,b=a<<1;
    for(let s=0;s<d;s++)if((s&(a|b))===b)U[(s^a^b)*d+s]=1;
    assert.deepEqual(U,product(L[i],T[i+1]));
    insert(U,i,m+i+1);
    insert(trans(U),i+1,m+i);
  }
  const last=Z(),w=B?h:h+(h>>1);
  for(let s=0;s<d;s++)if(!(s&w))last[(s|w)*d+s]=1;
  if(B){
    assert.deepEqual(last,product(L[m-1],grade));
    assert.deepEqual(trans(last),product(grade,T[m-1]));
    insert(last,m-1,2*m);
    insert(trans(last),2*m-1,2*m,neg(1));
  }else{
    assert.deepEqual(last,product(L[m-2],L[m-1]));
    insert(last,m-2,m-1);insert(trans(last),2*m-1,2*m-2);
  }
  const maps=[],spin=[];
  for(const {A,i,j,sign} of rows)for(const t of (q?range(q).slice(1):[-3,-2,-1,1,2,3])){
    const g=shift(I,t,A), gi=shift(I,neg(t),A),s=mul(t,sign);
    assert.deepEqual(product(g,gi),I);
    const M=[];
    for(let k=0;k<D;k++){
      const v=basis[k].slice();
      v[i]=add(v[i],mul(s,polar(k,j)));
      v[j]=add(v[j],neg(mul(s,polar(k,i))));
      if(B&&j===2*m)v[i]=add(v[i],neg(mul(mul(s,s),polar(k,i))));
      assert.deepEqual(product(product(g,ops[k]),gi),C(v));
      M.push(v);check++;
    }
    spin.push(g);maps.push(M);
  }
  console.log(kind+m,q?"F"+q:"integers","Clifford identities",check);
  return {mul,add,C,maps,spin,product,I,d,h,D};
}
function orbit(kind,m,q){
  const {mul,add,C,maps,spin,product,I,d,h,D}=setup(kind,m,q);
  const B=kind==="B",n=2*m;
  const bit=q===2?1:2;
  const num=v=>v.reduceRight((a,b)=>(a<<bit)|b,0);
  const vec=t=>tuples(n,i=>(t>>(i*bit))&(q-1));
  const norm=v=>range(m).reduce((s,i)=>add(s,mul(v[i],v[m+i])),0);
  // Sparse column action, omitting the grade coordinate for Sp.
  const cols=maps.map(M=>M.slice(0,n).map(row=>range(n).filter(i=>row[i]).map(i=>[i,row[i]])));
  const apply=(idx,t)=>{
    let ans=0;
    for(let i=0;i<n;i++){
      const x=t&(q-1);t>>=bit;
      if(x)for(const [j,y] of cols[idx][i])ans^=mul(x,y)<<(bit*j);
    }
    return ans;
  };
  const u=(1<<(bit*(m-1)))|(B?0:(1<<(bit*(n-1))));
  const parent=new Map([[u,null]]),store=[u];
  for(const t of store)for(let i=0;i<maps.length;i++){
    const x=apply(i,t);
    if(!parent.has(x)){parent.set(x,[t,i]);store.push(x)}
  }
  const universe=q**n;
  for(let t=0;t<universe;t++)assert.equal(parent.has(t),B?t!==0:norm(vec(t))===1);
  if(B){
    assert.equal(store.length,universe-1);
    console.log(kind+m,"F"+q,"transvection directions",store.length);
    return;
  }
  assert.equal(store.length,q**(n-1)-q**(m-1));
  const toggle=A=>tuples(d*d,i=>A[((Math.floor(i/d)^h)*d)+(i%d^h)]);
  for(const g of spin)assert(spin.some(v=>toggle(g).every((x,j)=>x===v[j])));
  const frob=q===4?A=>toggle(A).map(x=>mul(x,x)):A=>A;
  const fixed=store.filter(t=>{
    if(q===2)return true;
    const v=vec(t);
    const w=v.map(x=>mul(x,x));
    [w[m-1],w[n-1]]=[w[n-1],w[m-1]];
    return t===num(w);
  });
  assert.equal(fixed.length,q===4?136:120);
  const U=C(vec(u));
  assert.deepEqual(toggle(I),I);
  const matrices=[],words=[];
  for(const t of fixed){
    const v=C(vec(t));
    assert.deepEqual(frob(v),v);
    assert.deepEqual(product(v,v),I);
    const seq=[];let w=t;
    while(parent.get(w)){const [p,g]=parent.get(w);seq.push(g);w=p}
    let a=I,ainv=I;
    for(const i of seq){a=product(a,spin[i]);ainv=product(spin[i],ainv)}
    assert.deepEqual(product(product(a,U),ainv),v);
    const represented=product(a,toggle(ainv));
    assert.deepEqual(represented,product(v,U));
    matrices.push(v);words.push(represented);
  }
  for(let i=0;i<fixed.length;i++)for(let j=0;j<fixed.length;j++){
    const g=product(matrices[i],matrices[j]);
    assert.deepEqual(frob(g),g);
    assert.deepEqual(product(words[i],toggle(words[j])),g);
  }
  console.log(kind+m,q===4?"minus, F2":"plus, F2","split orbit",store.length,
    "fixed units",fixed.length,"fixed pairs",fixed.length**2);
}
for(const [kind,m] of [["B",3],["B",4],["D",4]])setup(kind,m,0);
for(const [kind,m,q] of [["B",3,2],["B",3,4],["B",4,2],["D",4,2],["D",4,4]])orbit(kind,m,q);

function factors(n){
  const a=[];for(let p=2;p*p<=n;p++)if(n%p===0){
    let e=0;while(n%p===0){n/=p;e++}
    a.push([p,e]);
  }if(n>1)a.push([n,1]);return a;
}
for(let f=1;f<=40;f++){
  const q=2**f,lo=factors(q-1),hi=factors(q+1);
  assert.equal(lo.some(([p])=>p>3),f>=3);
  assert.equal(hi.some(([p,e])=>p>3&&(p!==5||e>=2)),f>=4);
  assert.equal([...lo,...hi].some(([p])=>p>3),f>=2);
}
console.log("Parameter tiers checked by direct factorization for f from 1 to 40.");
