// Rank estimates of Abelian.md and transvection cycles of CentralInvolutions.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
const mod=(a,p)=>(a%p+p)%p;
const bits=n=>{let b=0;while(!(n&1)){b++;n/=2}return b};
function fieldTest(p){
  // a + b*D with D^2 a quadratic nonresidue, and D^p=-D.
  const ns=list(p).slice(1).find(a=>!list(p).some(x=>x*x%p===a));
  const n=p*p,xy=(a,b)=>mod(a,p)+p*mod(b,p);
  const mul=(v,w)=>{
    const [a,b,c,d]=[v%p,Math.floor(v/p),w%p,Math.floor(w/p)];
    return xy(a*c+ns*b*d,a*d+b*c);
  };
  const power=(a,e)=>{let r=1;for(;e;e>>=1,a=mul(a,a))if(e&1)r=mul(r,a);return r};
  const z=list(n).slice(1).find(a=>{
    const L=new Set([1]);for(const x of L)L.add(mul(x,a));return L.size===n-1;
  });
  assert(z);
  const b=bits(n-1)+1;
  const t=power(z,(n-1)>>(b-1));
  // Include all possible scalar and field parts in one Sylow group.
  const gs=list(1<<b,i=>[power(t,i>>1),i&1]);
  const dot=(x,y)=>xy(mul(x,y)%p,0); // trace up to a nonzero factor
  const act=([c,j],a)=>mul(c,j?power(a,p):a);
  const dual=([c,j],a)=>mul(j?power(a,p):a,power(c,n-2));
  for(const g of gs)for(const a of [1,p,z])for(const x of [1,p,z])
    assert.equal(dot(dual(g,a),act(g,x)),dot(a,x));
  const units=list(n).slice(1),perms=gs.map(g=>list(n,x=>dual(g,x)));
  const invols=perms.filter((P,i)=>i&&units.every(x=>P[P[x]]===x));
  const orbits=[1,z].map(a=>[...new Set(units.map(x=>mul(a,mul(x,x))))]);
  let d=1;for(let a=2;a!==1;a=a*2%p)d++;
  assert(d>=3);
  const rank=M=>{
    const pivot=new Map();let r=0;
    for(let w of M){
      while(w){
        const bit=w&-w;
        if(pivot.has(bit))w^=pivot.get(bit);
        else{pivot.set(bit,w);r++;break}
      }
    }
    return r;
  };
  const e=list(n,i=>1n<<BigInt(i));
  let single=Infinity,dbl=Infinity,count=0;
  for(const X of orbits){
    assert.equal(X.length,(n-1)/2);
    for(const P of invols){
      const rank1=d*rank(X.map(x=>e[x]^e[P[x]]));
      assert(rank1>b+3);assert(rank1>=(p-1)**2*d/4);
      single=Math.min(single,rank1);
      for(const R of perms){
        if(R===perms[0]||R===P)continue;
        const rank2=d*rank(X.map(x=>e[x]^e[P[x]]^e[R[x]]^e[P[R[x]]]));
        assert(rank2>2);assert(rank2>=(p-1)*(p-3)*d/8);
        dbl=Math.min(dbl,rank2);count++;
      }
    }
  }
  console.log("p",p,"semilinear Sylow",gs.length,"involutions",invols.length,
      "two-map tests",count,"min ranks",single,dbl);
}
for(const p of [5,7,11,13,17,19,23,29,31])fieldTest(p);

const parity=x=>{x^=x>>8;x^=x>>4;x^=x>>2;return (x^(x>>1))&1};
const apply=(A,x)=>A.reduce((s,w,i)=>x&(1<<i)?s^w:s,0);
const mul=(A,B)=>B.map(x=>apply(A,x));
const comm=(A,B)=>mul(mul(A,B),mul(A,B));
const T=(dim,f,w)=>list(dim,i=>(1<<i)^((f>>i)&1?w:0));
let identities=0;
for(let n=2;n<=4;n++){
  const V=list(1<<n),non=V.slice(1);
  for(const f of non)for(const g of non)for(const w of non)for(const v of non){
    if(parity(f&w)||parity(g&w)||parity(g&v)||!parity(f&v))continue;
    assert.deepEqual(comm(T(n,f,w),T(n,g,v)),T(n,g,w));identities++;
  }
}
console.log("Shear commutator identities",identities);
// Cycles of every length up to eight with a shared six-dimensional kernel.
for(let cycle=2;cycle<=8;cycle++){
  const d=7,n=cycle+d-1,ws=list(1<<(d-1),j=>j<<cycle);
  let seen=new Set();
  for(const w of ws){
    let current=T(n,1,w);
    for(let i=1;i<cycle;i++){
      const next=T(n,1<<i,1<<(i-1));
      current=comm(current,next);
      assert.deepEqual(current,T(n,1<<i,w));
    }
    seen.add(apply(current,1<<(cycle-1)));
  }
  assert.equal(seen.size,ws.length);
}
console.log("Directed shear cycles 2 through 8 each yield 64 transformations on the initial target space.");
