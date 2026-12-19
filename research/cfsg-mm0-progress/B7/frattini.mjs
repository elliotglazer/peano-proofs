// Independent checks for Frattini.md and Orbit.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
let primes=0;
for(let p=5;p<=257;p++){
  if(list(Math.floor(Math.sqrt(p))+1).slice(2).some(d=>p%d===0))continue;
  primes++;
  let d=1;
  for(let x=2;x!==1;x=2*x%p)d++;
  const lower=(p-1)**2*d/4;
  assert(lower>3*(p-2)+3);
  const firstK=d*Math.ceil((lower-2)/d);
  assert(firstK>4*p-6);
  assert((p-1)*(firstK-2)>(p-2)*(firstK+2));
  // Beyond the break point the second slope exceeds 1.
  const t=3*(p-2)+1;
  assert((p-1)*t>(p-2)*(t+3));
}
console.log("Strict rank break points verified for",primes,"primes from 5 through 257.");

// Noncommutative example in higher class. The direct product of two
// copies of UT3(8) and UT4(8) has the desired coprime-action pattern.
// Check the factors separately. On each UT3 a different plane coordinate
// scales the simple roots inversely. P0 scales by root height everywhere.
const e=list(8),times=e.map(u=>e.map(b=>{
  let c=0,a=u;
  while(b){ if(b&1)c^=a; b>>=1; a<<=1; if(a&8)a^=11; }
  return c;
}));
const pow=[1]; for(let i=1;i<7;i++)pow.push(times[2][pow.at(-1)]);
assert.equal(new Set(pow).size,7);
function unitriangular(n){
  const roots=[];
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)roots.push([a,b]);
  const ix=(a,b)=>roots.findIndex(([i,j])=>i===a&&j===b);
  const get=(x,t)=>(x>>>(3*t))&7;
  const triples=[];
  for(let k=0;k<roots.length;k++){
    const [a,b]=roots[k];
    for(let c=a+1;c<b;c++)triples.push([k,ix(a,c),ix(c,b)]);
  }
  const mul=(x,y)=>{
    let z=x^y;
    for(const [k,i,j] of triples)z^=times[get(x,i)][get(y,j)]<<(3*k);
    return z;
  };
  const inverse=x=>mul(x,mul(x,x)); // (I+N)^4=I.
  const comm=(x,y)=>mul(mul(inverse(x),inverse(y)),mul(x,y));
  const gens=roots.flatMap(([a,b],i)=>b===a+1?[1,2,4].map(t=>t<<(3*i)):[]);
  const closure=seeds=>{
    const S=new Set([0]);
    for(const x of S)for(const y of seeds)S.add(mul(x,y));
    return S;
  };
  const all=closure(gens);
  assert.equal(all.size,8**roots.length);
  const act=(x,h)=>roots.reduce((z,[a,b],i)=>{
    const w=h? b-a : n===4?0:[1,0,6][i];
    return z^(times[get(x,i)][pow[w]]<<(3*i));
  },0);
  const U=x=>act(x,false),P=x=>act(x,true);
  const diff=new Set(),C=new Set(),F=new Set(),Z=new Set();
  const rootMask=gens.reduce((a,b)=>a|b,0);
  for(const x of all){
    assert.equal(P(U(x)),U(P(x)));
    if(x)assert.notEqual(P(x),x);
    if(x===U(x))C.add(x);
    const y=mul(inverse(x),U(x));diff.add(y);
    if(!(x&rootMask))F.add(x);
    if(gens.every(z=>mul(x,z)===mul(z,x)))Z.add(x);
    assert(!(mul(x,x)&rootMask));
  }
  // Non-simple roots are obtained explicitly by commutators.
  const fgens=roots.flatMap(([a,b])=>b===a+1?[]:[1,2,4].map(t=>
    comm(1<<(3*ix(a,b-1)),t<<(3*ix(b-1,b)))));
  assert.deepEqual(closure(fgens),F);
  assert.equal(Z.size,8);
  for(const x of F)assert(C.has(x));
  const X=closure(diff);
  const Xprime=closure(gens.filter(x=>X.has(x)).flatMap(x=>
    gens.filter(y=>X.has(y)).map(y=>comm(x,y))));
  for(const x of X)for(const c of n===4?gens:C)assert.equal(mul(x,c),mul(c,x));
  assert.deepEqual(new Set([...X].filter(x=>C.has(x))),Xprime);
  assert.deepEqual(new Set([...X].filter(x=>F.has(x))),Xprime);
  assert.equal(X.size*C.size,Xprime.size*all.size);
  assert.equal(X.size,n===4?1:all.size);
  if(n===4){
    const [x,y,z]=[0,1,2].map(i=>1<<(3*ix(i,i+1)));
    assert(comm(comm(x,y),z)!==0);
  }
  console.log("UT"+n+"(8) order",all.size,"Frattini",F.size,"plane fixed",C.size,
    "differences subgroup",X.size,"derived",Xprime.size);
}
unitriangular(3);unitriangular(4);

// Stress the codimension-two step with a fixed-point-free order-five
// action on a 4-space. Enumerate all invariant alternating forms and
// all isotropic planes, including every non-invariant pair of planes.
const vectors=list(16),nz=vectors.slice(1),alpha=x=>((x<<1)^((x&8)?31:0));
const planes=new Map();
for(const a of nz)for(const b of nz)if(a!==b){
  const s=[0,a,b,a^b].sort((x,y)=>x-y); planes.set(s.join(),s);
}
assert.equal(planes.size,35);
const delta=vectors.map(x=>x^alpha(x));assert.equal(new Set(delta).size,16);
for(const x of vectors)assert.equal(alpha(alpha(alpha(alpha(alpha(x))))),x);
let forms=0,stresses=0;
for(let bits=1;bits<64;bits++){
  const B=(x,y)=>{
    let z=0,d=0;
    for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
      if((bits>>d++)&1)z^=((x>>i)&(y>>j))^((x>>j)&(y>>i));
    }
    return z&1;
  };
  if(!vectors.every(x=>vectors.every(y=>B(alpha(x),alpha(y))===B(x,y))))continue;
  forms++;assert(nz.every(x=>nz.some(y=>B(x,y))));
  for(const s of planes.values())if(s.every(x=>s.every(y=>!B(x,y)))){
    const sw=s.map(alpha),outside=sw.filter(y=>!s.includes(y));assert(outside.length);
    for(const y of outside){
      assert(sw.every(x=>!B(x,y)));
      stresses++;
    }
  }
}
assert.equal(forms,3);
assert.equal(stresses,120);
console.log("Invariant alternating forms",forms,"planes",planes.size,
  "moving isotropic plane/vector pairs",stresses);
