// Run with node modules.mjs. No packages required.
// Field elements are bits of polynomials over F_2, constant term first.
import assert from 'node:assert/strict';
const range=n=>Array.from({length:n},(_,i)=>i);
function field(k,poly) {
  const q=1<<k, F=range(q);
  function mul(a,b) {
    let c=0;
    while (b) {
      if (b&1) c^=a;
      a<<=1;
      if (a&q) a^=poly;
      b>>=1;
    }
    return c;
  }
  // The polynomial quotient is a field precisely when all nonzeros are units.
  for (const a of F.slice(1)) assert(F.some(b=>mul(a,b)===1));
  function frob(x,n) {
    while(n--)x=mul(x,x);
    return x;
  }
  assert(F.every(x=>frob(x,k)===x));
  return {q,F,mul,frob};
}

const triples=A=>A.flatMap(a=>A.flatMap(b=>A.map(c=>[a,b,c])));
const encode=v=>v.join('.');
const dot=(v,w,mul)=>v.reduce((s,a,i)=>s^mul(a,w[i]),0);
const outer=(v,w,mul)=>v.flatMap(x=>w.map(y=>mul(x,y)));
const groups=[[2,7],[3,11],[4,19],[6,67]];

function testFields(k,p) {
  const {q,F,mul,frob}=field(k,p);
  for(let s=2;k%s===0;s*=2) {
    const tau=x=>frob(x,k/s), K=F.filter(x=>tau(x)===x);
    assert.equal(K.length**s,q);
    // Scalar Frobenius over a direct sum. Check the lower bounds
    // through the nilpotence endpoint on a single summand.
    let span=F;
    for(let i=1;i<=s;i++) {
      span=[...new Set(span.map(x=>x^tau(x)))];
      assert.equal(span.length,2**(k-i*k/s));
    }
    // Symmetric displacement matrices. Each [a,b,c] denotes
    // [[a,b],[b,c]], acting from the dual Lagrangian to the first.
    let sym=0,zeroDet=0;
    for(const a of F) for(const b of F) for(const c of F) {
      if(tau(a)===a && tau(b)===b && tau(c)===c) {
        sym++;
        if(mul(a,c)===mul(b,b))zeroDet++;
      }
    }
    assert.equal(sym,K.length**3);
    assert.equal(zeroDet,K.length**2);
    assert(sym<q**2);
    assert(K.length<q);
    // Test all column groups fixed by the field map. Normalize
    // linear functionals at their first nonzero coordinate.
    const A=triples(K), forms=A.filter(u=>u.find(x=>x!==0)===1);
    assert.equal(forms.length,K.length**2+K.length+1);
    const seen=new Map();
    for(const f of forms) {
      const ker=A.filter(u=>dot(f,u,mul)===0);
      assert.equal(ker.length,K.length**2);
      const mats=ker.map(u=>outer(u,f,mul));
      assert.equal(new Set(mats.map(encode)).size,ker.length);
      for(const m of mats) {
        assert(m.every(x=>tau(x)===x));
        if(m.every(x=>x===0))continue;
        const key=encode(m);
        assert(!seen.has(key)); // distinct full columns meet in identity
        seen.set(key,encode(f));
      }
      // Each displacement kills the common plane, including all
      // previous displacements. Check this directly on the matrices.
      for(const m of mats) for(const u of ker) for(let i=0;i<3;i++)
        assert.equal(dot(m.slice(3*i,3*i+3),u,mul),0);
    }
    assert.equal(seen.size,forms.length*(K.length**2-1));
    // For upper triangular displacements [a,b,c] with entries
    // (1,2)=a,(2,3)=b,(1,3)=c, the only possibly nonzero product
    // entry is (1,3)=a*b'. Each quadratic family lies in one
    // of the two coordinate planes.
    const allowed=A.filter(([a,b])=>mul(a,b)===0);
    for(const [a,b] of allowed)for(const [x,y] of allowed) {
      const squareZero=mul(a,y)===0&&mul(x,b)===0;
      assert.equal(squareZero,(a===0&&x===0)||(b===0&&y===0));
    }
    for(let i=0;i<2;i++) assert.equal(allowed.filter(v=>!v[i]).length,K.length**2);
    console.log('field',q,'field order',s,'symplectic fixed',sym,
      'columns',forms.length,'size',K.length**2);
  }
  // Odd field degree has no nonidentity 2-power automorphism.
  const autos=range(k).filter(i=>F.every(x=>frob(x,i*(1<<k))===x));
  if(k%2===1)assert.deepEqual(autos,[0]);
}

function tensorExample() {
  const {F,mul}=field(2,7);
  // W=F_2^2 tensor F_2^2. The two module coordinates use
  // respectively its two columns or its two rows as elements of F_4.
  const tensor=(x,y)=>(x&1?y:0)^(x&2?y<<2:0);
  const col=w=>[(w&1)^((w>>1)&2),((w>>1)&1)^((w>>2)&2)];
  const row=w=>[w&3,w>>2];
  for(const x of F)for(const y of F) {
    assert.deepEqual(col(tensor(x,y)),[y&1?x:0,y&2?x:0]);
    assert.deepEqual(row(tensor(x,y)),[x&1?y:0,x&2?y:0]);
  }
  // A group of order 256 with two elementary subgroups of order 64.
  // Law (x,y,w)(a,b,c)=(x+a,y+b,w+c+x tensor b).
  const G=range(256);
  const prod=(u,v)=>u^v^(tensor(u&3,(v>>2)&3)<<4);
  const inv=u=>prod(u,prod(u,u));
  const U0=G.filter(u=>(u&12)===0), U1=G.filter(u=>(u&3)===0);
  assert.equal(U0.length,64);assert.equal(U1.length,64);
  for(const u of G) {
    assert.equal(prod(u,inv(u)),0);assert.equal(prod(inv(u),u),0);
    for(const v of G)for(const w of G)
      if(prod(prod(u,v),w)!==prod(u,prod(v,w)))assert.fail('associativity');
  }
  for(const U of [U0,U1]) for(const u of U) {
    assert.equal(prod(u,u),0);
    for(const v of U)assert.equal(prod(u,v),u^v);
  }
  const moved=new Set([0]);
  for(const u of U0)for(const v of U1) {
    const comm=prod(prod(u,v),prod(u,v));
    assert.equal(comm,tensor(u&3,v>>2&3)<<4);
    for(const w of moved)moved.add(w^comm);
  }
  assert.equal(moved.size,16);
  assert([...moved].every(w=>!(w&15)));
  for(const [U,V] of [[U0,U1],[U1,U0]]) {
    const E=new Set(V.map(v=>encode(U.map(u=>prod(v,prod(u,v))))));
    const C=U.filter(u=>V.every(v=>prod(u,v)===prod(v,u)));
    assert.equal(E.size,4);assert.equal(C.length,16);
  }
  // The four elementary displacements on either quotient are the
  // fixed-field columns, and commute with componentwise Frobenius.
  const sq=x=>mul(x,x), tau=u=>u.map(sq);
  for(const [x,a,b] of triples(F))for(const y of F) {
    const move=([v,w,z])=>[v,w^(y&1?v:0),z^(y&2?v:0)];
    assert.deepEqual(tau(move([x,a,b])),move(tau([x,a,b])));
  }
  console.log('tensor group',G.length,'U sizes',U0.length,U1.length,
    'commutator',moved.size,'images 4,4');
}
for(const [k,p] of groups)testFields(k,p);
tensorExample();
